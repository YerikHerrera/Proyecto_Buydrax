# Ejecución local en Visual Studio Code (sin Docker)

Este proyecto está preparado para correr localmente en VS Code.

## Requisitos
- PostgreSQL corriendo localmente (puerto 5432)
- Python 3.10+
- Node.js 18+
- VS Code

## Base de datos
1. Crea la base `buydrax` (o usa la que tengas).
2. Ejecuta el script principal: `BUYDRAX_final.sql` (o `BASE_DE_DATOS_BUYDRAX_CORREGIDA.sql` si prefieres el anterior).
3. Opcional: `SQL_RESET_PASSWORD_Admin123.sql` para resetear admin.

## Backend
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # edita DATABASE_URL si es necesario
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Frontend
```bash
cd frontend
npm install
npm run dev
```

Abre http://localhost:5173

## Pruebas de carga / rendimiento
Puedes usar herramientas como Locust, k6, JMeter o el propio VS Code con extensiones de profiling.
El backend corre con uvicorn en modo reload para desarrollo.
