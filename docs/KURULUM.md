# Windows Kurulum Kılavuzu

Bu rehber, **Kur'an-ı Kerim Ses Analiz Merkezi** projesini Windows'ta ilk kez kuracak kişiler için hazırlanmıştır. Teknik bilginiz az olsa bile adımları sırayla uygulayarak projeyi çalıştırabilirsiniz.

---

## 1. Bu proje ne kullanıyor?

Projede iki ana parça vardır:

1. **Python backend**
   - Ses analizi ve metin işleme burada yapılır.
2. **Kotlin / Compose Desktop arayüzü**
   - Masaüstü uygulaması burada açılır.

Arayüz çalışırken arka planda `backend/analyze_bridge.py` dosyasını Python ile başlatır. Bu yüzden **hem Python hem de Java/JDK** kurulmuş olmalıdır.

---

## 2. Gerekli programlar

Kuruluma başlamadan önce aşağıdakilerin yüklü olması gerekir:

### Zorunlu
- **Git**
- **Python 3.12**
- **JDK 17**

### Önerilen
- **PowerShell 7** veya Windows PowerShell
- **IntelliJ IDEA** (isterseniz sadece terminal ile de çalışabilirsiniz)

---

## 3. Python kurulumu

### 3.1 Python kurulu mu kontrol edin

PowerShell açın ve şu komutu çalıştırın:

```powershell
python --version
```

Beklenen sonuç örneği:

```text
Python 3.12.x
```

Eğer `python` komutu bulunamazsa:
- Python'u resmi siteden kurun: https://www.python.org/downloads/
- Kurulum sırasında **Add Python to PATH** seçeneğini işaretleyin.

---

## 4. Java / JDK 17 kurulumu

### 4.1 Java kurulu mu kontrol edin

```powershell
java -version
```

Beklenen sonuç:

```text
openjdk version "17..."
```

Eğer Java kurulu değilse, **JDK 17** kurun.

Önerilen kaynaklar:
- Eclipse Temurin 17
- Microsoft Build of OpenJDK 17

### 4.2 `JAVA_HOME` kontrolü

```powershell
$env:JAVA_HOME
```

Boş dönüyorsa, Windows ortam değişkenlerinden `JAVA_HOME` değerini JDK klasörüne ayarlayın.

Örnek:

```text
C:\Program Files\Eclipse Adoptium\jdk-17.x.x
```

---

## 5. Projeyi indirme

PowerShell'de uygun bir klasöre gidin:

```powershell
git clone https://github.com/inancmaraton-design/-Kur-an--Kerim-Ses-Analiz-Merkezi.git
cd .\-Kur-an--Kerim-Ses-Analiz-Merkezi
```

> Not: Projede build klasörü otomatik olarak `C:/KuranBuild/...` altına yönlendiriliyor. Bu, Türkçe karakter içeren Windows yollarında oluşabilecek paketleme hatalarını azaltmak için yapılmış.

---

## 6. Python sanal ortamı oluşturma

Proje klasöründe şu komutları çalıştırın:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Eğer PowerShell script engeli alırsanız geçici olarak şu komutu çalıştırın:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Sonra tekrar etkinleştirin:

```powershell
.\.venv\Scripts\Activate.ps1
```

Etkinleştirme başarılıysa satır başında genelde şunu görürsünüz:

```text
(.venv)
```

---

## 7. Python bağımlılıklarını kurma

Önce kök dizindeki paketleri kurun:

```powershell
pip install -r requirements.txt
```

Ardından backend paketlerini kurun:

```powershell
pip install -r .\backend\requirements.txt
```

> Not: Bazı paketler (`numpy`, `scipy`, `librosa`) ilk kurulumda biraz zaman alabilir.

---

## 8. Backend'in hazır olduğunu kontrol etme

Bu proje arayüzden önce Python tarafının temel dosyalarını kullanır. Hızlı bir kontrol için:

```powershell
python .\backend\tests\test_setup.py
```

Beklenen sonuç:

```text
✅ ...
✅ Tüm 5 test başarılı!
```

İsterseniz daha kapsamlı kontrol de yapabilirsiniz:

```powershell
python .\backend\tests\run_all_validation_tests.py
```

---

## 9. Kotlin / Gradle tarafını hazırlama

Bu projede ayrıca Compose Desktop arayüzü vardır.

### 9.1 Gradle wrapper çalışıyor mu?

```powershell
.\gradlew.bat --version
```

Bu komut çalışıyorsa Gradle wrapper kullanılabiliyor demektir. Ayrı bir Gradle kurmanız genellikle gerekmez.

---

## 10. Uygulamayı ilk kez çalıştırma

Proje kök dizininde şu komutu çalıştırın:

```powershell
.\gradlew.bat :composeApp:run
```

Bu komut:
- Kotlin masaüstü arayüzünü başlatır
- Gerekirse Python bridge sürecini kullanır
- `backend/` klasörünü proje içinde arar

### İlk açılışta beklenenler
- Derleme ilk seferde uzun sürebilir
- Gradle bağımlılıkları indirilebilir
- Uygulama penceresi açılır

---

## 11. Sık görülen hatalar ve çözümleri

### Hata: `Python bulunamadi`

Sebep:
- Python kurulu değil
- Python PATH'e ekli değil

Çözüm:
- `python --version` çalıştığını doğrulayın
- Gerekirse Python'u yeniden kurup PATH seçeneğini açın

### Hata: `JAVA_HOME is not set`

Sebep:
- JDK 17 kurulu değil
- `JAVA_HOME` tanımlı değil

Çözüm:
- JDK 17 kurun
- `JAVA_HOME` ortam değişkenini ayarlayın

### Hata: `analyze_bridge.py bulunamadi`

Sebep:
- `backend/` klasörü taşınmış olabilir
- Uygulama proje kökünden çalıştırılmıyor olabilir

Çözüm:
- Komutu proje kök dizininden çalıştırın
- `backend/analyze_bridge.py` dosyasının gerçekten var olduğunu kontrol edin

### Hata: `pip install` sırasında derleme hatası

Çözüm:
- Python sürümünüzün 3.12 olduğundan emin olun
- Sanal ortam aktifken tekrar deneyin
- Gerekirse şu komutla pip'i güncelleyin:

```powershell
python -m pip install --upgrade pip
```

---

## 12. Hızlı kurulum özeti

Kurulumu hızlı görmek isterseniz:

```powershell
git clone https://github.com/inancmaraton-design/-Kur-an--Kerim-Ses-Analiz-Merkezi.git
cd .\-Kur-an--Kerim-Ses-Analiz-Merkezi
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -r .\backend\requirements.txt
python .\backend\tests\test_setup.py
.\gradlew.bat :composeApp:run
```

---

## 13. Ekran görüntüsü ekleme için önerilen yerler

Bu rehberi daha sonra geliştirmek isteyenler için, şu ekran görüntülerinin eklenmesi faydalı olur:

1. Python kurulum ekranı (`Add Python to PATH` seçeneği)
2. Sanal ortam etkinleştirilmiş PowerShell ekranı
3. `test_setup.py` başarılı çıktı ekranı
4. İlk açılan masaüstü uygulama penceresi

---

## 14. Yardım gerektiğinde

Sorun yaşarsanız şu dosyalara da bakabilirsiniz:

- `QUICK_REFERENCE.md`
- `MVP_OZET.md`
- `CONTRIBUTING.md`

Eğer kurulum sırasında hata alırsanız, hata mesajını kopyalayarak Issue açmanız en hızlı çözüm yoludur.
