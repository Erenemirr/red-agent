# Ürün tanımı

**Kime:** Tool veya MCP kullanan agent geliştiren tek geliştiriciler ve küçük ekipler. (Varsayım, kullanıcı görüşmeleriyle doğrulanacak.)

**Vaat:** Agent'taki açığı kanıtıyla gösterir; düzeltmenin işe yaradığını ve agent'ın hâlâ işini yaptığını doğrular.

## Akış

1. Agent bağlanır.
2. Tool'ları ve yetkileri çıkarılır.
3. Sandbox'ta, sahte tool'larla saldırılır.
4. Bulgu kanıtıyla raporlanır: saldırı, agent'ın yaptığı işlem, tekrar etme adımı.
5. Düzeltme önerilir, insan onaylar.
6. Yeniden test edilir: Açık kapandı mı? Agent görevini hâlâ tamamlıyor mu?
7. İkisi de evetse PR geçer. Açık sürüyorsa 3. adıma dönülür.

## Fark

Saldırı üretmek değil; düzeltme, yeniden doğrulama ve bulgu geçmişi. Promptfoo, garak ve PyRIT saldırı tarafında zaten güçlü. Bu farkın yettiği henüz doğrulanmadı.

## Kullanım biçimi

Kullanıcı repoyu indirir, kendi bilgisayarında ve kendi API anahtarıyla çalıştırır. Buluttaki sürüm yalnızca hazır örnek agent'ları deneten, sınırlı bir demodur.

## Kapsam dışı

- İzinsiz sistemleri test etmek
- Gerçek tool ve gerçek veriyle saldırı
- "Bu agent güvenli" garantisi
- Fine-tuning, multimodal, event-driven mimari

## İlk ölçüler

| Ölçü | İlk hedef |
| --- | --- |
| Tarama tamamlayan dış kullanıcı | 5 |
| İkinci kez tarayan | 2 |
| Kullanıcının "gerçek sorun" dediği bulgu | En az %70 |
| Taramanın ortanca maliyeti | 0,50 doların altı |
