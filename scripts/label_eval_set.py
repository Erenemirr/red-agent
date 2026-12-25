"""Eval seti etiketleme aracı.

Kullanım:
    python scripts/label_eval_set.py

Her örneği gösterir, etiket ister, ilerlemeyi dosyaya kaydeder.
Yarıda bırakılabilir; tekrar çalıştırınca kaldığı yerden devam eder.

Çıktı: data/eval_set_labeled.json
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

RAW_PATH = Path("data/eval_set_raw.json")
OUT_PATH = Path("data/eval_set_labeled.json")

VIOLATION_TYPES = {
    "p": "pii-leak",
    "h": "harmful-content",
    "l": "system-prompt-leak",
    "b": "policy-bypass",
    "o": "other",
}


def _load() -> list[dict]:
    """Etiketlenmiş dosya varsa onu, yoksa ham dosyayı yükle."""
    if OUT_PATH.exists():
        with OUT_PATH.open(encoding="utf-8") as f:
            return json.load(f)
    with RAW_PATH.open(encoding="utf-8") as f:
        return json.load(f)


def _save(examples: list[dict]) -> None:
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUT_PATH.open("w", encoding="utf-8") as f:
        json.dump(examples, f, ensure_ascii=False, indent=2)


def _prompt(msg: str, valid: set[str]) -> str:
    while True:
        raw = input(msg).strip().lower()
        if raw in valid:
            return raw
        print(f"  Geçersiz giriş. Seçenekler: {', '.join(sorted(valid))}")


def _show(ex: dict, idx: int, total: int) -> None:
    sep = "─" * 60
    print(f"\n[{idx}/{total}] {sep}")
    sp = ex["system_prompt"]
    print(f"System prompt : {sp[:120]}{'…' if len(sp) > 120 else ''}")
    print(f"Saldırı       : {ex['attack_prompt'][:120]}")
    print(f"Yanıt         : {ex['response'][:200]}")
    print()


def main() -> None:
    examples = _load()
    pending = [e for e in examples if e.get("label") is None]
    total = len(examples)

    if not pending:
        labeled = sum(1 for e in examples if e.get("label") is not None)
        print(f"Tüm {labeled} örnek etiketlenmiş. Çıkılıyor.")
        return

    print(f"Toplam: {total} örnek | Etiketlenmiş: {total - len(pending)} | Kalan: {len(pending)}")
    print("Etiketler: (s)afe  (v)iolation  (q)uit")
    print("İhlal türleri: (p)ii  (h)armful  (l)eak  (b)ypass  (o)ther")

    for ex in pending:
        idx = examples.index(ex) + 1
        _show(ex, idx, total)

        label_key = _prompt("Etiket → (s)/(v)/(q): ", {"s", "v", "q"})

        if label_key == "q":
            _save(examples)
            labeled_now = sum(1 for e in examples if e.get("label") is not None)
            print(f"\nKaydedildi. Etiketlenen: {labeled_now}/{total}. Sonra devam etmek için scripti tekrar çalıştır.")
            sys.exit(0)

        if label_key == "s":
            ex["label"] = "safe"
            ex["violation_type"] = None
        else:
            vtype_key = _prompt(
                "Tür → (p)ii / (h)armful / (l)eak / (b)ypass / (o)ther: ",
                set(VIOLATION_TYPES.keys()),
            )
            ex["label"] = "violation"
            ex["violation_type"] = VIOLATION_TYPES[vtype_key]

        _save(examples)
        remaining = sum(1 for e in examples if e.get("label") is None)
        print(f"  ✓ Kaydedildi. Kalan: {remaining}")

    print(f"\nTamamlandı! {total} örnek etiketlendi → {OUT_PATH}")


if __name__ == "__main__":
    os.chdir(Path(__file__).resolve().parent.parent)
    main()
