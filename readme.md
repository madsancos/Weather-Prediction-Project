# ☀️ Yağış Tahmin Modeli (Rainfall Prediction Model)

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.2-orange?style=for-the-badge&logo=scikit-learn)
![XGBoost](https://img.shields.io/badge/XGBoost-1.7-red?style=for-the-badge&logo=ai)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30-brightgreen?style=for-the-badge&logo=streamlit)

## 🚀 Projeye Genel Bakış
Avustralya hava durumu verilerini kullanarak, yarın yağmur yağıp yağmayacağını yüksek doğrulukla tahmin eden uçtan uca bir makine öğrenmesi projesi.

## 🛠️ Temel Özellikler
- **Özellik Mühendisliği (Feature Engineering):** Zaman bazlı öznitelikler ve fiziksel etkileşim metrikleri.
- **Model Karşılaştırması:** Logistic Regression, Random Forest ve XGBoost performans analizi.
- **Dengesiz Veri Yönetimi:** `scale_pos_weight` parametresi ile dengesiz veri seti optimizasyonu.
- **Arayüz:** Kullanıcı dostu Streamlit paneli ile gerçek zamanlı tahmin mekanizması.

## 💻 Kullanılan Teknolojiler
- **Programlama Dili:** Python
- **ML Kütüphaneleri:** Scikit-learn, XGBoost
- **Veri İşleme:** Pandas, NumPy
- **Arayüz/Dashboard:** Streamlit
- **Model Kayıt:** Joblib

## 📊 Model Başarımı

| Metrik | Değer |
| :--- | :--- |
| **Accuracy (Doğruluk)** | ~%82 |
| **ROC-AUC** | ~0.89 |
| **Algoritma** | XGBoost |

## ⚙️ Kurulum
Gerekli kütüphaneleri yükleyin:
```bash
pip install pandas numpy scikit-learn xgboost streamlit joblib
```
## 🚀 Projeyi Çalıştırma
```bash
streamlit run app.py
```

## 💾 Kaydedilmiş Dosyalar

- sweather_model.pkl: Eğitilmiş XGBoost modeli.
- smodel_columns.pkl: Tahmin için sütun eşleştirme dosyası.

## 🔮 Gelecek Geliştirmeler

- LightGBM ve CatBoost modellerinin entegrasyonu.
- SHAP analizi ile model yorumlanabilirliğinin artırılması

## 🏢 Nihai Değerlendirme & Kullanım Alanları

Bu proje, klasik makine öğrenmesi ve güçlü özellik mühendisliği kombinasyonunun, hava durumu tahminleme gibi dinamik alanlarda ne kadar etkili olabileceğini kanıtlamaktadır.

 Endüstriyel Uygulama Alanları:
- 🌦️ Meteorolojik tahmin ve erken uyarı sistemleri
- 🚜 Tarımsal planlama ve verim analizi
- 🛡️ Sigortacılık risk analizleri
- 🚚 Lojistik ve operasyonel rota planlama
- 🚨 Afet ve kriz yönetimi


---
## 👨‍💻 Geliştirici
Serdar ÖNAL İnşaat Mühendisi | Yapay Zeka & Veri Bilimi Uygulayıcısı