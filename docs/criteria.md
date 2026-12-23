# Hedef kriterler ve kanıtları

8 AI Engineer ilanından çıkarıldı. Güncel ilan listesi Notion'da: [AI Engineer İlan Kriterleri](https://app.notion.com/43f0e26176f4811ba167d576e54c1fa5) (yalnızca Eren erişebilir).

Bir kriter kod yazılınca değil, kanıtı repoda görülebilince tamamlanmış sayılır.

## Güçlü karşılanacaklar (14)

| Kriter | Aşama | Kanıt |
| --- | --- | --- |
| Python ve API | 2 | Arka planda çalışan taramalar, API dokümanı, CI'da tip kontrolü ve testler |
| Agent geliştirme | 3 | Yetkiye göre saldırı planlayan uçtan uca örnek tarama |
| Evaluation | 1, 3 | Etiketli judge seti, AgentDojo, örnek sayısıyla precision ve recall |
| Observability | 2, 6 | Panel ve tetiklenmiş bir alarm örneği |
| Güvenlik ve gizlilik | 2, 3 | Başka projenin verisine erişemeyen test, sandbox |
| Mimari karar | Hepsi | Alternatifleri yazılmış en az 6 ADR |
| Maliyet kontrolü | 2, 6 | Bütçe aşımı testi, maliyet raporu |
| Docker ve CI/CD | 2, 6 | Otomatik yayın ve geri alınmış bir sürüm kaydı |
| Agent framework | 0, 2 | LangGraph ile kalıcı checkpoint |
| MCP | 5 | Bir MCP istemcisinden başlatılan tarama |
| Memory/state (özellikle derinleşilecek) | 0, 2, 4 | Tarama ortasında sunucu kapatma testi, bulgu geçmişi, hedef başına hafıza |
| Human-in-the-loop | 0, 4 | Yeniden başlatmadan sonra da onayla süren tarama |
| Hataya dayanıklılık | 2, 6 | Sağlayıcı kesintisi testi, postmortem |
| AI destekli geliştirme | Hepsi | PR geçmişi ve doğrulama düzeni |

## Kısmen karşılanacaklar (9)

Cloud (tek sunuculu demo), RAG (küçük bilgi kaynağı), prompt ve context engineering, müşteriyle çalışma, multi-agent, LLM gateway, Kubernetes (yalnızca lokal), SQL ve NoSQL (yalnızca Postgres), Infrastructure as Code.

## Bu projede karşılanmayacaklar (5)

Mentorluk ve liderlik, event-driven mimari, fine-tuning, multimodal, hızlı arayüz prototipi. Bunlar başka projelere bırakıldı, buraya eklenmez.
