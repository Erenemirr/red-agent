---
name: pr-hazirla
description: Bir issue tamamlandığında PR açmadan önce kullanılır. Testleri çalıştırır, değişikliği Eren'e anlatır, PR açıklamasını doldurur.
---

# PR hazırlama

1. `git diff main...HEAD` ile değişikliğin tamamını oku. Issue dışında bir şey varsa ayır veya kullanıcıya söyle.
2. `ENABLE_TRACING=false pytest -q` çalıştır. Başarısızsa PR açma. CI'da lint ve tip kontrolü varsa onları da çalıştır.
3. Diff'i eleştirel bir reviewer gibi incele: kaçan durum, gizli bilgi, gereksiz karmaşıklık, eksik test. Bulduğunu düzelt.
4. `.github/PULL_REQUEST_TEMPLATE.md` başlıklarını doldur. Yalnızca gerçekten çalıştırdığın testi yaz.
5. Bu değişiklikten 2-3 mülakat sorusu yaz. Cevaplarını PR'a yazma.
6. Branch'i push et ve `gh pr create` ile PR aç.
7. Eren'e Türkçe özet ver: ne, neden, neyi değiştirdi, hangi alternatif elendi. Soruları sor, cevabını eleştirel değerlendir.
8. Dur. Merge kararı ve işlemi Eren'indir.

Aşama bitiş şartı sağlandıysa aynı PR'da `docs/roadmap.md` kutusunu işaretle.
