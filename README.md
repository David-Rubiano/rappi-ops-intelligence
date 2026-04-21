# 🤖 Rappi Ops Intelligence

Una aplicación interactiva basada en Inteligencia Artificial diseñada para analizar bases de datos logísticas, detectar anomalías y generar insights estratégicos de operaciones.

## 🚀 Características Principales

* **Chat de Investigación (Reactivo):** Agente SQL conversacional que permite explorar métricas y órdenes usando lenguaje natural.
* **Sistema de Insights (Proactivo):** Motor de análisis que escanea tendencias de 3 semanas, compara benchmarks de ciudades y detecta variaciones >10% en métricas clave.
* **Exportación y Distribución:** Generación de reportes ejecutivos en PDF en memoria (RAM).
* **Arquitectura Orientada a Eventos:** Integración con orquestador externo (n8n) vía Webhooks para la distribución asíncrona de reportes.

## 🛠️ Tecnologías Utilizadas

* **Frontend & Framework:** Streamlit
* **Core AI & Orquestación:** LangChain, Google Gemini 3.1 Flash
* **Base de Datos:** SQLite (`db_rappi.db`)
* **Integraciones:** Python `requests`, `fpdf`, `n8n` (Webhooks)

## ⚙️ Requisitos Previos

Para ejecutar este proyecto localmente, necesitas tener instalado Python 3.9+ y crear un archivo `.env` en la raíz del proyecto con las siguientes variables:

GOOGLE_API_KEY=tu_clave_de_google_ai_studio

La solución se dividion en 2 dos paginas 
Página: app.py = Bot Conversacional de Datos (70% del peso)  
Página: Pages/insight.py = Sistema de Insights Automáticos (30% del peso) 

## RUN - para ejecutar el proyecto se debe ejecutar en la terminal el siguiente comando
streamlit run app.py