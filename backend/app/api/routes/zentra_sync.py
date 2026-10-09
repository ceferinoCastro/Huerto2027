"""Administrative import from Zentra Cloud v4."""
from datetime import date, datetime, time, timedelta, timezone
from math import isfinite
from secrets import compare_digest
from zoneinfo import ZoneInfo

import httpx
from fastapi import APIRouter, Header, HTTPException, Request
from pydantic import BaseModel
from pymongo import UpdateOne
from pymongo.errors import PyMongoError

from app.db.mongodb import LOCALITY_DEVICE_SN

router = APIRouter(prefix="/admin/zentra")
URL = "https://zentracloud.com/api/v4/get_readings/"
CHILE = ZoneInfo("America/Santiago")
KEY = ("device_sn", "port_number", "sensor_sn", "variable", "timestamp_utc")


class ImportInput(BaseModel):
    localidad: str
    desde: date | None = None
    hasta: date | None = None


def documents(data, serial, start, end):
    result = {}
    for variable, channels in data.items():
        for channel in channels:
            meta = channel["metadata"]
            if meta.get("device_sn") != serial:
                raise ValueError("Serial inesperado")
            for row in channel["readings"]:
                ts = row.get("timestamp_utc")
                value = row.get("value")
                if type(ts) not in (int, float) or not start <= ts < end:
                    continue
                if value is not None and (type(value) not in (int, float) or not isfinite(value)):
                    continue
                doc = {k: meta.get(k) for k in
                       ("device_name", "device_sn", "port_number", "sensor_name", "sensor_sn")}
                doc.update({k: row.get(k) for k in
                            ("datetime", "tz_offset", "precision", "error_flag", "error_description", "mrid")})
                doc.update(variable=variable, timestamp_utc=ts, value=value,
                           units=(meta.get("units") or "").strip())
                doc["datetime"] = doc["datetime"] or datetime.fromtimestamp(ts, CHILE).isoformat()
                result[tuple(doc[k] for k in KEY)] = doc
    pairs = {}
    for key, doc in result.items():
        if doc["sensor_name"] == "ATMOS 14" and doc["variable"] in ("Vapor Pressure", "VPD") and not doc["error_flag"]:
            pairs.setdefault(key[:3] + key[4:], {})[doc["variable"]] = doc
    for identity, pair in pairs.items():
        vp, vpd = pair.get("Vapor Pressure"), pair.get("VPD")
        key = identity[:3] + ("Percent Relative Humidity",) + identity[3:]
        alias = identity[:3] + ("Relative Humidity",) + identity[3:]
        if key in result or alias in result or not vp or not vpd:
            continue
        a, b = vp["value"], vpd["value"]
        if a is not None and b is not None and a >= 0 and b >= 0 and a + b > 0:
            result[key] = dict(vp, variable=key[3], units="%", value=round(100*a/(a+b), 1),
                               derivada=True, precision=None, mrid=None,
                               error_description="Calculada desde Vapor Pressure y VPD")
    return result


@router.post("/importar")
async def import_readings(payload: ImportInput, request: Request,
                          x_zentra_admin_key: str = Header(default="")):
    settings = request.app.state.zentra_settings
    key = settings.zentra_admin_key.get_secret_value()
    if not key or not compare_digest(key.encode(), x_zentra_admin_key.encode()):
        raise HTTPException(403, "Clave administrativa inválida o módulo deshabilitado")
    token = settings.api_token.get_secret_value()
    if not token:
        raise HTTPException(503, "Zentra aún no está configurado")
    serial = LOCALITY_DEVICE_SN.get(payload.localidad)
    if not serial:
        raise HTTPException(422, "No hay un datalogger Zentra configurado para este huerto")
    now = datetime.now(timezone.utc)
    if bool(payload.desde) != bool(payload.hasta):
        raise HTTPException(422, "Indique ambas fechas o deje ambas vacías")
    if payload.desde and (not 0 <= (payload.hasta - payload.desde).days < 10 or payload.hasta > now.astimezone(CHILE).date()):
        raise HTTPException(422, "Seleccione hasta diez días, sin fechas futuras")
    lock = request.app.state.zentra_lock
    if lock.locked():
        raise HTTPException(409, "Ya hay una importación en curso")
    async with lock:
        try:
            col = request.app.state.mongodb.zentra_readings()
            if payload.desde:
                start = datetime.combine(payload.desde, time.min, CHILE)
                end = min(now, datetime.combine(payload.hasta + timedelta(days=1), time.min, CHILE))
            else:
                last = await col.find_one({"device_sn": serial, "timestamp_utc": {"$type": "number"}},
                                          sort=[("timestamp_utc", -1)])
                start = (datetime.fromtimestamp(last["timestamp_utc"], timezone.utc) - timedelta(hours=1)
                         if last else now - timedelta(days=1))
                end = min(now, start + timedelta(days=9))
            if start >= end:
                raise HTTPException(422, "El intervalo no contiene tiempo transcurrido")
            async with httpx.AsyncClient(timeout=20) as client:
                response = await client.get(URL, headers={"Authorization": token}, params={
                    "device_sn": serial, "output_format": "json",
                    "start_date": start.astimezone(CHILE).strftime("%Y-%m-%d %H:%M:%S"),
                    "end_date": end.astimezone(CHILE).strftime("%Y-%m-%d %H:%M:%S"),
                })
                response.raise_for_status()
                data = response.json()["data"]
            rows = documents(data, serial, start.timestamp(), end.timestamp())
            inserted = 0
            ops = [UpdateOne(dict(zip(KEY, ident)), {"$setOnInsert": doc}, upsert=True)
                   for ident, doc in rows.items()]
            for i in range(0, len(ops), 500):
                inserted += (await col.bulk_write(ops[i:i+500], ordered=False)).upserted_count
        except httpx.HTTPError as exc:
            code = exc.response.status_code if isinstance(exc, httpx.HTTPStatusError) else None
            raise HTTPException(502, f"Zentra no respondió correctamente{f' (HTTP {code})' if code else ''}") from None
        except (TypeError, KeyError, ValueError, AttributeError):
            raise HTTPException(502, "La respuesta de Zentra no tiene el formato esperado") from None
        except (PyMongoError, RuntimeError):
            raise HTTPException(503, "MongoDB no completó la importación; puede reintentar el intervalo") from None
        return {"equipo": serial, "lecturas": len(rows), "insertadas": inserted,
                "existentes": len(rows)-inserted, "hasta": end.isoformat(), "pendiente": end < now and not payload.desde}
