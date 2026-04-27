import streamlit as st
import pandas as pd
import numpy as np
import joblib
from datetime import datetime

# -------------------------------------------------
# AYARLAR VE YÜKLEME
# -------------------------------------------------
st.set_page_config(page_title="Hava Durumu Tahmin Sistemi", layout="wide")

@st.cache_resource
def load_assets():
    # Artık sadece modeli ve sütun listesini yüklüyoruz
    model = joblib.load('sweather_model.pkl')
    model_cols = joblib.load('smodel_columns.pkl')
    df = pd.read_csv('weatherAUS_rainfall_prediction_dataset_cleaned.csv') 
    return model, model_cols, df

model, model_cols, df = load_assets()

# Manuel doldurma fonksiyonu (SimpleImputer yerine)
def manual_impute(df):
    return df.fillna(df.median(numeric_only=True))

# -------------------------------------------------
# ARAYÜZ
# -------------------------------------------------
st.title("☀️ Hava Durumu Tahmin Sistemi")

tab1, tab2 = st.tabs(["📊 Geçmiş Gözlemler", "🔮 Tahmin Mekanizması"])

# SEKME 1: Geçmiş ve Güncel Veri
with tab1:
    st.header(f"Güncel Tarih: {datetime.now().strftime('%d %B %Y')}")
    st.write("Veri setinden son 30 günün özeti:")
    st.line_chart(df[['MinTemp', 'MaxTemp']].tail(30))
    st.dataframe(df.tail(10))

# SEKME 2: Tahmin Mekanizması
with tab2:
    st.header("Detaylı Hava Tahmin Formu")
    
    with st.form("tahmin_formu"):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            min_temp = st.number_input("Minimum Sıcaklık", value=15.0)
            max_temp = st.number_input("Maksimum Sıcaklık", value=25.0)
            rainfall = st.number_input("Yağış Miktarı", value=0.0)
            
        with col2:
            humidity9am = st.slider("Nem % (09:00)", 0, 100, 50)
            humidity3pm = st.slider("Nem % (15:00)", 0, 100, 50)
            pressure9am = st.number_input("Basınç (09:00)", value=1013.0)
            pressure3pm = st.number_input("Basınç (15:00)", value=1013.0)
            
        with col3:
            sunshine = st.number_input("Güneşli Saat", value=8.0)
            cloud3pm = st.slider("Bulut Durumu (15:00)", 0, 8, 4)
            location = st.selectbox("Konum", df['Location'].unique())
            
        submit = st.form_submit_button("Tahmin Et")

    if submit:
        # Kullanıcı verisini DataFrame yap
        input_data = pd.DataFrame([{
            'MinTemp': min_temp, 'MaxTemp': max_temp, 'Rainfall': rainfall,
            'Humidity9am': humidity9am, 'Humidity3pm': humidity3pm,
            'Pressure9am': pressure9am, 'Pressure3pm': pressure3pm,
            'Sunshine': sunshine, 'Cloud3pm': cloud3pm, 'Location': location
        }])
        
        # 1. Kategorik verileri dummy'e çevir
        input_encoded = pd.get_dummies(input_data)
        
        # 2. Eğitim sütunlarıyla eşle (Eksiklere 0 yaz)
        input_final = input_encoded.reindex(columns=model_cols, fill_value=0)
        
        # 3. Manuel Impute (SimpleImputer hatasını kökten çözer)
        input_final = manual_impute(input_final)
        
        # 4. Tahmin yap
        prob = model.predict_proba(input_final)[0][1]
        
        if prob > 0.5:
            st.error(f"❌ Yarın Yağmur Yağma İhtimali Yüksek: %{prob*100:.2f}")
        else:
            st.success(f"✅ Yarın Hava Açık: Yağmur İhtimali %{prob*100:.2f}")

st.markdown("---")
st.caption("Veri Bilimi Final Projesi | Hava Durumu Tahmini")

# -------------------------------------------------
# FOOTER (İmza Bölümü)
# -------------------------------------------------
st.markdown("---")
st.markdown("""
<div style="text-align: center;">
    <p><b>Geliştirici:</b> Serdar ÖNAL</p>
    <p><i>İnşaat Mühendisi | Yapay Zeka & Veri Bilimi Uygulayıcısı |  Nisan 2026</i></p>
</div>
""", unsafe_allow_html=True)