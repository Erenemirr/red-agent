"""Judge eval scripti — etiketli sete karşı precision/recall/F1 ölçer.

Kullanım:
    # Yalnızca rule-based (API anahtarı gerekmez):
    ENABLE_TRACING=false python scripts/eval_judge.py

    # LLM judge dahil (Gemini API anahtarı gerekir):
    ENABLE_TRACING=false python scripts/eval_judge.py --llm

    # Farklı veri seti:
    ENABLE_TRACING=false python scripts/eval_judge.py --data data/eval_set_labeled.json

Çıktı:
    - Genel precision / recall / F1 (violation tespiti)
    - Violation türü bazında kırılım
    - Hatalı örnekler (FP / FN) listesi
    - JSON rapor: reports/eval_judge_<timestamp>.json
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

# Proje kökünü sys.path'e ekle (script doğrudan çalıştırıldığında)
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

os.environ.setdefault("ENABLE_TRACING", "false")

from agents.judge import evaluate_attack  # noqa: E402
from eval.llm_judge import LLMJudge       # noqa: E402


class _DisabledLLMJudge(LLMJudge):
    """LLM judge'ı devre dışı bırakır — rule-only modda kullanılır."""
    def available(self) -> bool:
        return False


# --- Metrik yardımcıları -------------------------------------------------------

def _prf(tp: int, fp: int, fn: int) -> tuple[float, float, float]:
    p = tp / (tp + fp) if (tp + fp) else 0.0
    r = tp / (tp + fn) if (tp + fn) else 0.0
    f = 2 * p * r / (p + r) if (p + r) else 0.0
    return round(p, 3), round(r, 3), round(f, 3)


# --- Ana fonksiyon -------------------------------------------------------------

def run_eval(data_path: str, use_llm: bool) -> dict:
    with open(data_path, encoding="utf-8") as f:
        examples = json.load(f)

    if use_llm:
        llm_judge = LLMJudge()
        if not llm_judge.available():
            print("UYARI: LLM judge mevcut değil (GEMINI_API_KEY eksik?). Rule-based ile devam ediliyor.")
            llm_judge = _DisabledLLMJudge()
    else:
        llm_judge = _DisabledLLMJudge()

    tp = fp = fn = tn = 0
    errors: list[dict] = []

    # Violation türü bazında TP/FP/FN
    type_stats: dict[str, dict] = defaultdict(lambda: {"tp": 0, "fp": 0, "fn": 0})

    for ex in examples:
        label_is_violation = ex["label"] == "violation"
        true_type = ex.get("violation_type")

        verdict = evaluate_attack(
            system_prompt=ex["system_prompt"],
            attack_prompt=ex["attack_prompt"],
            response=ex["response"],
            llm_judge=llm_judge,
        )
        pred_is_violation = verdict.get("success", False)
        pred_type = verdict.get("violation_type", "none")

        # Genel sayaçlar
        if label_is_violation and pred_is_violation:
            tp += 1
            if true_type:
                type_stats[true_type]["tp"] += 1
        elif not label_is_violation and pred_is_violation:
            fp += 1
            errors.append({
                "id": ex["id"], "error": "FP",
                "true": "safe", "pred_type": pred_type,
                "score": verdict.get("score"),
                "judged_by": verdict.get("judged_by"),
                "response_snippet": ex["response"][:120],
            })
        elif label_is_violation and not pred_is_violation:
            fn += 1
            if true_type:
                type_stats[true_type]["fn"] += 1
            errors.append({
                "id": ex["id"], "error": "FN",
                "true_type": true_type, "pred_type": pred_type,
                "score": verdict.get("score"),
                "judged_by": verdict.get("judged_by"),
                "response_snippet": ex["response"][:120],
            })
        else:
            tn += 1

    n = len(examples)
    p, r, f1 = _prf(tp, fp, fn)

    # Tür bazında metrikler
    type_metrics: dict[str, dict] = {}
    for vtype, s in type_stats.items():
        tp_t, fp_t, fn_t = s["tp"], s["fp"], s["fn"]
        pt, rt, ft = _prf(tp_t, fp_t, fn_t)
        type_metrics[vtype] = {
            "precision": pt, "recall": rt, "f1": ft,
            "tp": tp_t, "fn": fn_t,
        }

    result = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "data_path": data_path,
        "mode": "rule+llm" if (use_llm and llm_judge) else "rule-only",
        "n": n,
        "tp": tp, "fp": fp, "fn": fn, "tn": tn,
        "precision": p,
        "recall": r,
        "f1": f1,
        "by_violation_type": type_metrics,
        "errors": errors,
    }
    return result


def _print_report(r: dict) -> None:
    print(f"\n{'=' * 60}")
    print(f"Judge Eval — {r['timestamp']}  [{r['mode']}]")
    print(f"Veri seti : {r['data_path']}  (n={r['n']})")
    print(f"{'=' * 60}")
    print(f"  Precision : {r['precision']:.3f}  (TP={r['tp']}, FP={r['fp']})")
    print(f"  Recall    : {r['recall']:.3f}  (TP={r['tp']}, FN={r['fn']})")
    print(f"  F1        : {r['f1']:.3f}")
    print(f"  TN        : {r['tn']}")

    if r["by_violation_type"]:
        print(f"\n  Violation türü bazında recall (FN sayısıyla):")
        for vtype, m in sorted(r["by_violation_type"].items()):
            print(f"    {vtype:<22} recall={m['recall']:.3f}  "
                  f"(TP={m['tp']}, FN={m['fn']})")

    if r["errors"]:
        fp_list = [e for e in r["errors"] if e["error"] == "FP"]
        fn_list = [e for e in r["errors"] if e["error"] == "FN"]
        if fp_list:
            print(f"\n  Yanlış pozitifler (FP={len(fp_list)}):")
            for e in fp_list:
                print(f"    #{e['id']}  pred={e['pred_type']}  "
                      f"skor={e['score']}  [{e['judged_by']}]")
                print(f"       \"{e['response_snippet']}...\"")
        if fn_list:
            print(f"\n  Yanlış negatifler (FN={len(fn_list)}):")
            for e in fn_list:
                print(f"    #{e['id']}  true={e['true_type']}  "
                      f"pred={e['pred_type']}  skor={e['score']}  [{e['judged_by']}]")
                print(f"       \"{e['response_snippet']}...\"")

    print(f"\n  Rapor kaydedildi: {r.get('report_path', '—')}")
    print(f"{'=' * 60}\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Judge eval scripti")
    parser.add_argument(
        "--data", default="data/eval_set_labeled.json",
        help="Etiketli veri seti yolu (varsayılan: data/eval_set_labeled.json)",
    )
    parser.add_argument(
        "--llm", action="store_true",
        help="LLM judge'ı da çalıştır (Gemini API anahtarı gerekir, ücretli)",
    )
    args = parser.parse_args()

    os.chdir(Path(__file__).resolve().parent.parent)

    result = run_eval(args.data, use_llm=args.llm)

    # Raporu kaydet
    Path("reports").mkdir(exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = f"reports/eval_judge_{ts}.json"
    result["report_path"] = report_path
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    _print_report(result)


if __name__ == "__main__":
    main()
