# 🧠 SentimEs – Análisis de Sentimientos y Emociones en Español

## 📌 Descripción
SentimEs es una aplicación web desarrollada en **Python** y **Streamlit** que permite analizar **sentimientos** y **emociones** en texto en **español** utilizando **Hugging Face** y **pysentimiento**.  
Ideal para análisis de opiniones, redes sociales, comentarios y más.

---

## 🚀 Funcionalidades
- Análisis de **Sentimientos** (Muy Positivo, Positivo, Neutral, Negativo, Muy Negativo).
- Análisis de **Emociones** (Alegría, Tristeza, Enojo, Miedo, Amor, Asco, Sorpresa, Otros).
- Visualización de resultados en tabla y gráficos interactivos.
- Interfaz simple y amigable, ejecutable desde cualquier navegador.

---

## 🛠️ Instalación y Uso

### **1. Clonar repositorio**
```bash
git clone https://github.com/Dilanpc1/Analizar_sentimientos_emociones_IA.git
cd SentimEs
```

### **2. Crear entorno virtual (opcional pero recomendado)**
```bash
python -m venv venv
source venv/Scripts/activate
```

### **3. Instalar dependencias**
```bash
pip install -r requirements.txt
```

### **4. Configurar variables de entorno**
Crear el archivo `.env` con tu token de Hugging Face:
```
HUGGINGFACE_API_TOKEN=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
```

### **5. Ejecutar la aplicación**
```bash
streamlit run app.py
```
Abrirá automáticamente en tu navegador en [http://localhost:8501](http://localhost:8501).

---

## 📂 Estructura del Proyecto
```
SentimEs/
│── app.py                          # Código principal de la aplicación
│── .env                            # Token de Hugging Face
│── requirements.txt                # Dependencias necesarias
│── README.md                       # Documentación general
│── Manual del Programado.pdf       # Documentación general
│── Manual del Usuario.pdf          # Documentación general
```

---

## 👨‍💻 Tecnologías Usadas
- **Python 3.8+**
- **Streamlit**
- **Hugging Face API**
- **pysentimiento**
- **pandas / requests / dotenv**

---

## 📜 Licencia
Este proyecto es de uso académico y demostrativo.
