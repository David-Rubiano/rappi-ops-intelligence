## Tecnologías Utilizadas

* Frontend & Framework:Streamlit
* Core AI & Orquestación: LangChain, Google Gemini 3.1 Flash
* Base de Datos: SQLite (db_rappi.db)
* Integraciones: Python requests, fpdf, n8n (Webhooks) para envio de correo

## Requisitos Previos

Para ejecutar este proyecto localmente, se necesita tener instalado Python 3.9+ y crear un archivo `.env` en la raíz del proyecto con las siguientes variables:

- GOOGLE_API_KEY=########################

en el correo se adjunta GOOGLE_API_KEY temporal.

La solución se dividio en 2 dos páginas 
Página: app.py = Bot Conversacional de Datos 
Página: Pages/insight.py = Sistema de Insights Automáticos

# RUN - para ejecutar el proyecto se debe ejecutar en la terminal el siguiente comando
streamlit run app.py