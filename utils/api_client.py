"""Cliente HTTP reutilizable para las pruebas de API (basado en requests)."""
import logging

import requests

from utils.config import BASE_URL_API, TIMEOUT_API

logger = logging.getLogger(__name__)


class ApiClient:
    """Envuelve requests.Session: arma la URL completa y registra cada petición en el log."""

    def __init__(self, base_url=BASE_URL_API):
        self.base_url = base_url.rstrip("/")
        self.sesion = requests.Session()
        self.sesion.headers.update({"Content-Type": "application/json; charset=UTF-8"})

    def _enviar(self, metodo, endpoint, **kwargs):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        logger.info("%s %s %s", metodo, url, kwargs.get("json") or kwargs.get("params") or "")
        respuesta = self.sesion.request(metodo, url, timeout=TIMEOUT_API, **kwargs)
        logger.info("-> %s (%.0f ms)", respuesta.status_code, respuesta.elapsed.total_seconds() * 1000)
        return respuesta

    def get(self, endpoint, params=None):
        return self._enviar("GET", endpoint, params=params)

    def post(self, endpoint, datos):
        return self._enviar("POST", endpoint, json=datos)

    def put(self, endpoint, datos):
        return self._enviar("PUT", endpoint, json=datos)

    def delete(self, endpoint):
        return self._enviar("DELETE", endpoint)

    def cerrar(self):
        self.sesion.close()
