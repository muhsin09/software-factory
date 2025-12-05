# Software Factory

**Software Factory**, yazılım gereksinim dokümanlarını (Spec) otomatik olarak analiz eden ve bunları yönetilebilir teknik görevlere (GitHub Issues) dönüştüren yapay zeka destekli bir araçtır.

## 🚀 Özellikler

- **AI Destekli Analiz**: Google Gemini modelini kullanarak detaylı gereksinim dokümanlarını analiz eder.
- **Otomatik Issue Oluşturma**: Analiz edilen gereksinimleri otomatik olarak GitHub Issue'larına dönüştürür.
- **Yapılandırılmış Çıktı**: Her issue için başlık, detaylı açıklama, kabul kriterleri ve etiketler oluşturur.

## 🛠 Kurulum

Projenin çalışabilmesi için aşağıdaki çevre değişkenlerinin (Environment Variables) tanımlanmış olması gerekir:

- `GEMINI_API_KEY`: Google Gemini API anahtarı.
- `GITHUB_TOKEN`: GitHub API erişim token'ı (Repo okuma/yazma izni gereklidir).
- `GITHUB_REPOSITORY`: İşlem yapılacak GitHub deposu (Örn: `kullanici/repo`).

## 📦 Kullanım

1. **Gereksinim Dokümanı Hazırlama**: Proje gereksinimlerini Markdown formatında hazırlayın.
2. **Onaylama**: Hazırladığınız dosyayı `specs/approved/` klasörüne ekleyin.
3. **Çalıştırma**: Script, en son eklenen dosyayı otomatik olarak algılar ve işler.

```bash
python scripts/ai_pm.py
```

## 📂 Proje Yapısı

- `scripts/ai_pm.py`: Ana uygulama scripti.
- `.github/workflows/`: GitHub Actions otomasyon dosyaları.
- `specs/approved/`: İşlenecek gereksinim dokümanlarının bulunduğu klasör.

## 🤝 Katkıda Bulunma

1. Bu repoyu forklayın.
2. Yeni bir özellik dalı (feature branch) oluşturun.
3. Değişikliklerinizi commitleyin ve pushlayın.
4. Bir Pull Request oluşturun.
