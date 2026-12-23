# 0002. Ana kullanım yerel, bulut yalnızca demo

**Durum:** Kabul edildi, 2026-12-23

**Bağlam:** Kullanıcı başına LLM maliyetini biz ödersek ayda yaklaşık 20 dolarlık bütçe yetmez.

**Seçenekler:** (a) Barındırılan çok kullanıcılı servis. (b) Yalnızca yerel araç. (c) Yerel araç ve küçük bulut demosu.

**Karar:** (c). Kullanıcı kendi bilgisayarında, kendi API anahtarıyla çalıştırır. Demo tek küçük sunucudadır.

**Sonuçları:** Demo yalnızca hazır örnek agent'ları çalıştırır, dışarıdan adres kabul etmez. Günlük tarama sınırı uygulamanın içindedir; bütçe alarmı tek başına harcamayı durdurmaz. Kullanıcı hesapları ilk sürümde gerekmeyebilir, proje izolasyonu gerekir.
