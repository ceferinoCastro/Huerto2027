# Huerto2027 — Instalación

Stack: backend FastAPI+MongoDB (puerto 8000), frontend legacy estático (puerto 5500), frontend2 estático (puerto 5600).

## 1. Descomprimir
```bash
unzip huerto2027.zip -d /opt/huerto2027
cd /opt/huerto2027
```

## 2. Backend
```bash
cd backend
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```


Arrancar:
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```
Producción: correr bajo systemd/supervisor, no en foreground.

## 3. Seed inicial (una sola vez, OBLIGATORIO)
Sin este paso los gráficos funcionan pero **los carteles no aparecen** (la colección de MongoDB queda vacía).
```bash
python backend/scripts/migrate_educational_posters.py
python backend/scripts/seed_campaign_lettuce_ranges.py
```
Verificar que cargó:
```bash
curl http://localhost:8000/api/v1/carteles   # debe devolver "count" > 0
```

## 4. Frontend
Estático, sin build. Servir `frontend2/` (versión activa) y opcionalmente `frontend/` (legacy).

```bash
cd frontend2 && python3 -m http.server 5600
cd frontend  && python3 -m http.server 5500   # opcional, legacy
```

En producción, usar Nginx en vez de `http.server`:
```nginx
location /api/ { proxy_pass http://127.0.0.1:8000/api/; }
location /     { root /opt/huerto2027/frontend2; try_files $uri $uri/ /index.html; }
```

**Antes de exponer al público**, editar `API_BASE_URL` en `frontend2/configuracion.js` (y `frontend/js/configuracion.js` si se usa) para que apunte al dominio/IP real del backend, no a `127.0.0.1:8000`.

## 5. Verificación
```bash
curl http://localhost:8000/api/v1/           # backend responde
curl -I http://localhost:5600/                # frontend2 sirve
```
Abrir el frontend en navegador y confirmar que carga datos sin errores CORS/502 en consola.

## Sincronización Zentra desde frontend2

Configure `API_TOKEN` (el valor completo del encabezado Authorization usado
en el sincronizador anterior) y `ZENTRA_ADMIN_KEY` (una clave larga y distinta)
en `backend/.env`. Reinicie FastAPI. En desarrollo, ejecute `frontend2/servidor.py`
desde su carpeta y abra **Sincronización Zentra**. Ingrese la clave administrativa
y elija un huerto. Para la primera prueba, escoja un día conocido. Repita la
importación: las lecturas existentes deben contarse sin volver a insertarse.

La carga incremental retrocede una hora para recuperar lecturas tardías. Si hay
una brecha superior a nueve días, puede completar el historial por intervalos.
Ejecute un solo proceso importador; el bloqueo es local al proceso. Detenga el
sincronizador anterior antes de habilitar este módulo en la misma base.
