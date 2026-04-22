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

## Configuración del Orquestador de envio de correo(n8n)

Para facilitar la evaluación del envío de correos, he incluido el flujo de n8n preconfigurado con los siguientes pasos.

1. Abre tu instancia de n8n.
2. Ir a Workflows y haz clic en "Add workflow".
3. Abrir el menú superior derecho y selecciona "Import from File".
4. Subir el archivo `n8n_workflow_rappi.json` incluido en este repositorio.
5. Configurar las credenciales en el nodo de correo electrónico y activa el webhook de producción.