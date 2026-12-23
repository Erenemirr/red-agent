---
name: pr-hazirla
description: Bir issue tamamlandığında PR açmadan önce kullanılır. Testleri çalıştırır, değişikliği Eren'e anlatır, PR açıklamasını doldurur.
---

# PR hazırlama

1. `git diff main...HEAD` ile değişikliğin tamamını oku. Issue dışında bir şey varsa ayır veya kullanıcıya söyle.
2. `ENABLE_TRACING=false pytest -q` çalıştır. Başarısızsa PR açma. CI'da lint ve tip kontrolü varsa onları da çalıştır.
3. Diff'i eleştirel bir reviewer gibi incele: kaçan durum, gizli bilgi, gereksiz karmaşıklık, eksik test. Bulduğunu düzelt.
4. `.github/PULL_REQUEST_TEMPLATE.md` başlıklarını doldur. Yalnızca gerçekten çalıştırdığın testi yaz.
5. Branch'i push et ve `gh pr create` ile PR aç.
6. Eren'e Türkçe özet ver: ne, neden, neyi değiştirdi, hangi alternatif elendi. Konuşma içinde 2-3 soru sor (GitHub'a yazma).
8. Dur. Merge kararı ve işlemi Eren'indir.

Aşama bitiş şartı sağlandıysa aynı PR'da `docs/roadmap.md` kutusunu işaretle.
