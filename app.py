import os
import requests
import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from pysentimiento import create_analyzer

# Cargar variables de entorno
load_dotenv()

st.set_page_config(page_title="SentimEs – Análisis de Texto", page_icon="🧠")
st.title("🧠 SentimEs – Análisis de Sentimientos y Emociones (ES)")

# Token de Hugging Face
HF_TOKEN = os.getenv("HUGGINGFACE_API_TOKEN", "").strip()
if not HF_TOKEN:
    st.error("No se encontró el token de Hugging Face. Agrega tu token en el archivo .env")
    st.stop()

# Área de texto
texto = st.text_area("Ingresa texto para analizar:", height=200)

# Selección del tipo de análisis
tipo_analisis = st.sidebar.selectbox("Selecciona el tipo de análisis", ["Sentimiento", "Emociones"])

# Mapas de traducción
mapa_sentimientos = {
    "VERY NEGATIVE": "Muy Negativo",
    "NEGATIVE": "Negativo",
    "NEUTRAL": "Neutral",
    "POSITIVE": "Positivo",
    "VERY POSITIVE": "Muy Positivo"
}

mapa_emociones = {
    "joy": "Alegría",
    "anger": "Enojo",
    "sadness": "Tristeza",
    "fear": "Miedo",
    "love": "Amor",
    "surprise": "Sorpresa",
    "disgust": "Asco",
    "others": "Otros",
}

# Función para analizar Sentimiento vía API y traducir etiquetas
def analizar_sentimiento(texto):
    modelo_sentimiento = "tabularisai/multilingual-sentiment-analysis"
    url = f"https://api-inference.huggingface.co/models/{modelo_sentimiento}"
    headers = {"Authorization": f"Bearer {HF_TOKEN}"}
    payload = {"inputs": texto}
    try:
        resp = requests.post(url, headers=headers, json=payload, timeout=60)
        resp.raise_for_status()
        resultados = resp.json()
        if isinstance(resultados, list) and len(resultados) > 0:
            if isinstance(resultados[0], list):
                resultados = resultados[0]
            df = pd.DataFrame(resultados)
            if "label" in df.columns and "score" in df.columns:
                # Convertir a mayúsculas y traducir
                df["Etiqueta"] = df["label"].str.upper().map(mapa_sentimientos)
                df.rename(columns={"score": "Confianza"}, inplace=True)
                return df[["Etiqueta", "Confianza"]]
        return None
    except requests.exceptions.RequestException as e:
        st.error(f"Error en la API de Sentimiento: {e}")
        return None

# Función para analizar Emociones usando pysentimiento y traducir etiquetas
def analizar_emocion(texto):
    try:
        analyzer = create_analyzer(task="emotion", lang="es")
        result = analyzer.predict(texto)
        etiquetas = [mapa_emociones.get(k, k) for k in result.probas.keys()]
        df = pd.DataFrame({"Etiqueta": etiquetas, "Confianza": list(result.probas.values())})
        return df
    except Exception as e:
        st.error(f"No se pudieron procesar las emociones: {e}")
        return None

# Botón para analizar
if st.button("Analizar"):
    if not texto.strip():
        st.warning("Escribe algo para analizar")
    else:
        if tipo_analisis == "Sentimiento":
            df = analizar_sentimiento(texto)
            if df is not None and not df.empty:
                st.subheader("Resultados de Sentimiento")
                st.dataframe(df, use_container_width=True)
                st.subheader("Confianza por etiqueta (Sentimiento)")
                st.bar_chart(df.set_index("Etiqueta")["Confianza"])
            else:
                st.info("No se pudieron obtener resultados de Sentimiento.")
        else:  # Emociones
            df = analizar_emocion(texto)
            if df is not None and not df.empty:
                st.subheader("Resultados de Emociones")
                st.dataframe(df, use_container_width=True)
                st.subheader("Confianza por etiqueta (Emociones)")
                st.bar_chart(df.set_index("Etiqueta")["Confianza"])
            else:
                st.info("No se pudieron obtener resultados de Emociones.")
