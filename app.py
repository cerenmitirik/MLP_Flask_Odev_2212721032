from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Modeli yükle
model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # --- VERİLERİ AL ---
        age = int(request.form['age'])
        bmi = float(request.form['bmi'])
        children = int(request.form['children'])
        smoker = int(request.form['smoker'])
        region_tr = request.form['region'] # Kullanıcının seçtiği TR bölgesi

        # --- VALIDATION (KONTROL) ---
        # HTML'de engelledik ama Python tarafında da garanti olsun
        if age < 0 or bmi < 0 or children < 0:
            return render_template('index.html', prediction_text='Lütfen pozitif değerler giriniz!')

        # --- BÖLGE EŞLEŞTİRME (MAPPING) ---
        # Modelimiz ABD verisiyle eğitildi (southwest, southeast, northwest, northeast).
        # Türkiye bölgelerini bu bölgelere mantıken eşleştiriyoruz (Simülasyon).
        
        region_southeast = 0
        region_southwest = 0

        # Kural: 
        # Marmara & Ege -> Pahalı bölgeler olsun (Northeast/Southeast gibi)
        # Anadolu -> Daha uygun bölgeler olsun
        
        if region_tr == 'akdeniz' or region_tr == 'ege':
            region_southeast = 1  # ABD verisinde southeast en pahalıydı, burayı turistik yerlere atadık.
        elif region_tr == 'diger': 
            region_southwest = 1
        # Marmara ve İç Anadolu için ikisi de 0 kalır (Base region)
        
        # --- TAHMİN ---
        features = np.array([[age, bmi, children, smoker, region_southeast, region_southwest]])
        prediction_dollar = model.predict(features)[0]
        
        # --- DOLAR -> TL ÇEVİRME (SİMÜLASYON) ---
        # Model dolar çıktısı veriyor. Bunu güncel kurla (örn: 34) çarpıp TL yapalım.
        # Bu sayede sonuç Türkiye şartlarına uygun görünür.
        dolar_kuru = 34.50 
        prediction_tl = prediction_dollar * dolar_kuru
        
        # Sonucu düzenle
        output = f"{prediction_tl:,.2f}" # Binlik ayracı koyar (örn: 150.000,00)

        return render_template('index.html', prediction_text=f'Tahmini Yıllık Sigorta: ₺{output}')

    except Exception as e:
        return render_template('index.html', prediction_text=f'Hata: {e}')

if __name__ == "__main__":
    app.run(debug=True)