"""Traducción de errores de dominio a HTTP con dobles, sin Docker."""

from datetime import datetime

from fastapi.testclient import TestClient

from citas_api.api.app import Dependencias, crear_app
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria


def _cliente():
    return TestClient(
        crear_app(
            Dependencias(
                RepositorioEnMemoria(), NotificadorEspia(), RelojFijo(datetime(2026, 11, 23, 9))
            )
        )
    )


def test_cita_inexistente_se_traduce_a_http_404():
    with _cliente() as cliente:
        r = cliente.delete("/citas/99999")
    assert r.status_code == 404
    assert r.json() == {"detail": "La cita no existe"}


def test_datos_invalidos_se_traducen_a_http_422():
    with _cliente() as cliente:
        r = cliente.post(
            "/citas",
            json={
                "paciente": "A",
                "telefono": "600111222",
                "especialidad": "odontologia",
                "inicio": "2026-11-30T10:00:00",
            },
        )
    assert r.status_code == 422
    assert r.json() == {"detail": "Especialidad desconocida"}


def test_el_cliente_de_pruebas_no_necesita_crear_motor_sql():
    with _cliente() as cliente:
        r = cliente.get("/salud")
    assert r.status_code == 200
    assert r.json() == {"estado": "ok"}
