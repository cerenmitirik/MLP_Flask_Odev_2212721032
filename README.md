# 🏥 Sağlık Sigortası Maliyet Tahmini

Bu proje, Makine Öğrenmesi (Çoklu Doğrusal Regresyon) yöntemleri kullanılarak kişilerin yıllık sağlık sigortası masraflarını tahmin eden bir web uygulamasıdır. 
Proje kapsamında veri ön işleme, geriye doğru eleme (Backward Elimination) ve model eğitimi adımları uygulanmış; sonuçlar Flask tabanlı bir arayüz ile sunulmuştur.

## 📋 Proje İçeriği ve Dosyalar

* **`Medical_Cost_Prediction.ipynb`**: Veri seti üzerinde yapılan tüm analizleri ve model eğitim kodlarını içerir.
    * Veri Ön İşleme (Kayıp Veri, Label & One-Hot Encoding)
    * Backward Elimination ile İstatistiksel Eleme (P-Value Analizi)
    * Model Eğitimi ve Başarı Testleri (R², MAE, MSE)
* **`app.py`**: Flask web uygulamasının arka plan kodlarıdır. Modeli yükler ve kullanıcıdan gelen veriyi işleyerek tahmin üretir.
* **`model.pkl`**: Eğitilmiş regresyon modelinin kaydedilmiş dosyasıdır.
* **`templates/index.html`**: Kullanıcının veri girişi yaptığı arayüz tasarımıdır.
* **`insurance.csv`**: Modelin eğitilmesinde kullanılan veri setidir.

 ## ⚙️ Kurulum (Installation)

Projeyi kendi bilgisayarınızda çalıştırmak için aşağıdaki adımları izleyin:

1.  Bu repoyu bilgisayarınıza indirin (ZIP olarak veya `git clone` ile).
2.  Gerekli Python kütüphanelerini yükleyin:
    ```bash
    pip install flask pandas scikit-learn numpy statsmodels
    ```
3.  Terminali açıp proje klasörüne gidin.

## 🚀 Kullanım (Usage)

Uygulamayı başlatmak için terminale şu komutu yazın:

```bash
python app.py

Özellikler:
Bölge Simülasyonu: Model ABD verisiyle eğitilmiş olsa da, arayüzde Türkiye bölgeleri (Marmara, Ege vb.) seçtirilir ve arka planda modelin anlayacağı formata çevrilir.
Güvenlik: Negatif yaş veya BMI girişi engellenmiştir.
Kur Hesabı: Tahmin edilen Dolar sonucu, güncel kur simülasyonu ile TL'ye çevrilerek gösterilir.

📊 Model Başarısı ve Analiz
Model geliştirilirken Backward Elimination yöntemi kullanılmıştır.

Elenen Değişkenler: 'sex' (Cinsiyet) ve 'region_northwest' değişkenleri P-Value değerleri 0.05'ten yüksek olduğu için modelden çıkarılmıştır.
Başarı Skoru (R²): 0.78
Yorum: Modelimiz veriyi %78 oranında doğru açıklayabilmektedir, bu da tek bir regresyon modeli için başarılı bir sonuçtur.
