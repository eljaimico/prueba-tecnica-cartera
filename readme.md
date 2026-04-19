# 📊 Análisis de Cartera Financiera

## 🚀 Descripción
Proyecto que permite extraer, almacenar y analizar la evolución de la cartera financiera en Colombia.

## 🧩 Componentes

### 🔹 RPA (Python)
- Extracción de datos desde datos.gov.co
- Limpieza y transformación

### 🔹 Base de Datos (PostgreSQL)
- Almacenamiento estructurado

### 🔹 API (FastAPI)
Endpoints:
- `/cartera` → consulta por entidad y tipo
- `/resumen` → resumen por tipo

### 🔹 Dashboard (Power BI)
- Análisis de tendencias
- Filtros interactivos

## ⚙️ Ejecución

```bash
pip install -r requirements.txt
python -m uvicorn api:app --reload