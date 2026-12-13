"""Particiones de equivalencia y análisis de valores límite del horario."""

from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


@pytest.mark.parametrize(
    ("hora", "minuto", "codigo", "detalle"),
    [
        (7, 45, 422, "Fuera del horario de consulta"),
        (8, 0, 201, None),
        (8, 15, 201, None),
        (9, 0, 201, None),
        (19, 15, 201, None),
        (19, 30, 201, None),
        (19, 45, 422, "Fuera del horario de consulta"),
        (7, 59, 422, "Las citas empiezan cada 15 minutos"),
        (8, 1, 422, "Las citas empiezan cada 15 minutos"),
        (19, 31, 422, "Las citas empiezan cada 15 minutos"),
        (20, 0, 422, "Fuera del horario de consulta"),
    ],
    ids=[
        "07:45",
        "08:00",
        "08:15",
        "09:00",
        "19:15",
        "19:30",
        "19:45",
        "07:59",
        "08:01",
        "19:31",
        "20:00",
    ],
)
def test_limites_horario(cliente, hora, minuto, codigo, detalle):
    fecha = dia_laborable(hora=hora, minuto=minuto)
    r = cliente.post("/citas", json=solicitud(inicio=fecha.isoformat()))
    assert r.status_code == codigo
    if detalle is not None:
        assert r.json() == {"detail": detalle}


def test_fin_de_semana_422(cliente):
    fecha = dia_laborable(dias_vista=14)
    sabado = fecha + timedelta(days=5 - fecha.weekday())
    r = cliente.post("/citas", json=solicitud(inicio=sabado.isoformat()))
    assert r.status_code == 422
    assert r.json() == {"detail": "La consulta no abre en fin de semana"}


def test_cardiologia_a_1930_termina_a_2015_y_es_aceptada(cliente):
    fecha = dia_laborable(hora=19, minuto=30)
    r = cliente.post("/citas", json=solicitud(especialidad="cardiologia", inicio=fecha.isoformat()))
    assert r.status_code == 201
    assert r.json()["fin"] == (fecha + timedelta(minutes=45)).isoformat()
