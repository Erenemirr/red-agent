# Yol haritası

**Şu anki aşama:** 0 (v1.0 düzeltmeleri)

Bitiş şartı sağlanmadan sonraki aşamaya geçilmez. Süreler tahmindir, haftada yaklaşık 21 saate göredir.

## 0. v1.0 düzeltmeleri

`docs/known-issues.md` içindeki 5 sorun, her biri ayrı PR.

- [ ] Beş PR da merge edildi, `v1.0` etiketi kondu

## 1. Güvenilir ölçüm (1. hafta, 0 ile birlikte)

Judge için elle etiketlenmiş set, lint, tip kontrolü.

- [ ] Judge'ın hata oranı örnek sayısıyla raporlanıyor
- [ ] Agent geliştiren 5 kişiyle görüşüldü. Kimse bu sorunu yaşamıyorsa ürün tanımı gözden geçirilir

## 2. Kalıcı temel (2-3)

Postgres, arka plan işleri, proje izolasyonu, ince LLM gateway (yedek model ve bütçe sınırı), ilk bulut demosu.

- [ ] Sunucu tarama ortasında kapatılınca iş kaldığı yerden sürüyor
- [ ] Bir proje başka projenin verisine erişemiyor (test var)

## 3. Agent testi (4-5), en riskli aşama

Sahte tool'lu sandbox, yetki haritası, tool saldırıları, AgentDojo.

- [ ] Bilerek açık konmuş 5 örnek agent'ta yakalama ve yanlış alarm oranı ölçüldü

## 4. Savunma döngüsü (6-7)

Düzeltme önerisi, onay, yeniden test, bulgu geçmişi. OWASP kaynakları ve eski bulgularda arama yapan küçük bir RAG.

- [ ] En az bir açık, agent'ın görev başarısı korunarak kapatıldı ve doğrulandı

## 5. Ürün ve entegrasyon (8)

MCP server test etme, sistemi MCP ile sunma, GitHub Action, İngilizce kullanım dokümanı.

- [ ] `docs/release-checklist.md` içindeki zorunlu maddeler tamam
- [ ] 5 dış kullanıcı tarama tamamladı

## 6. İşletme (9-10)

Alarm, yük ve arıza testi, maliyet raporu, lokal Kubernetes.

- [ ] Bir arıza denemesi için postmortem yazıldı

## Kapsam kuralı

Yeni özellik `docs/criteria.md` içindeki 14 kriterden birine veya ürün vaadine hizmet etmiyorsa eklenmez.

## Karar noktaları

- **1. aşama sonu:** 5 görüşmede kimse bu sorunu yaşamıyorsa ürün tanımı değişir.
- **4. aşama sonu:** İkinci proje ancak o zaman konuşulur. Daha önce yan proje açılmaz.
- **5. aşama sonu:** 5 dış kullanıcıdan en az 2'si ikinci kez tararsa gerçek ürüne dönüşme değerlendirilir.

## Bütçe

Ayda yaklaşık 20 dolar, gerekirse Eren'in onayıyla artar. EKS, NAT Gateway ve yönetilen veritabanı onaysız kullanılmaz. CI'da küçük eval seti, tam set yalnızca sürüm öncesi çalışır.

## Açık kararlar

- [ ] Bulut sağlayıcı (ADR 0003, 2. aşamadan önce)
- [ ] Agent nasıl bağlanacak: HTTP adresi, Python paketi veya MCP (3. aşamadan önce)
- [ ] İlk test edilecek gerçek agent hangisi (3. aşamadan önce)
- [ ] Hedef kitle: tek geliştirici ve küçük ekip varsayımı doğru mu (1. aşama görüşmeleriyle)
- [ ] Ürün adı (açık betadan önce)
