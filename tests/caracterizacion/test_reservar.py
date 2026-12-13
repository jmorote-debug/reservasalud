"""Caracterización de las reservas: comportamientos actuales, no mejoras."""

from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


def test_cardiologia_dura_45_minutos(cliente):
    inicio = dia_laborable(hora=9)
    r = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )
    assert r.status_code == 201
    assert r.json()["fin"] == (inicio + timedelta(minutes=45)).isoformat()
    assert r.json()["profesional"] == "Dra. Lucía Ferrer"


def test_misma_hora_asigna_profesional_siguiente(cliente):
    inicio = dia_laborable().isoformat()
    primero = cliente.post("/citas", json=solicitud(inicio=inicio))
    segundo = cliente.post("/citas", json=solicitud(inicio=inicio, telefono="600111333"))
    assert primero.status_code == 201
    assert segundo.status_code == 201
    assert primero.json()["profesional"] == "Dr. Pablo Santos"
    assert segundo.json()["profesional"] == "Dra. Elena Vidal"


def test_sin_profesionales_libres_409_y_sin_sms_extra(cliente, buzon_sms):
    inicio = dia_laborable().isoformat()
    for telefono in ("600111222", "600111333"):
        assert (
            cliente.post("/citas", json=solicitud(telefono=telefono, inicio=inicio)).status_code
            == 201
        )
    antes = len(buzon_sms.mensajes())
    r = cliente.post("/citas", json=solicitud(telefono="600111444", inicio=inicio))
    assert r.status_code == 409
    assert r.json() == {"detail": "No hay profesionales libres"}
    assert len(buzon_sms.mensajes()) == antes


def test_telefono_con_espacios_llega_normalizado_al_sms(cliente, buzon_sms):
    r = cliente.post("/citas", json=solicitud(telefono="+34 600 111 222"))
    assert r.status_code == 201
    assert buzon_sms.mensajes()[0]["para"] == "34600111222@sms.reservasalud.test"


def test_sms_confirmacion_exactamente_igual_al_original(cliente, buzon_sms):
    inicio = dia_laborable(hora=11)
    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))
    assert r.status_code == 201
    assert buzon_sms.mensajes() == [
        {
            "para": "34600111222@sms.reservasalud.test",
            "asunto": "Cita confirmada",
            "texto": f"ReservaSalud: cita de dermatologia el {inicio:%d/%m/%Y} "
            f"a las {inicio:%H:%M} con Dr. Pablo Santos. Ref. 1",
        }
    ]


@pytest.mark.parametrize(
    ("cambios", "detalle"),
    [
        ({"especialidad": "traumatologia"}, "Especialidad desconocida"),
        ({"paciente": ""}, "Faltan datos del paciente"),
        ({"telefono": "123"}, "Teléfono no válido"),
        ({"telefono": "600-111-222"}, "Teléfono no válido"),
        ({"inicio": "no-es-una-fecha"}, "Fecha no válida"),
        ({"inicio": "2020-01-02T10:00:00"}, "No se puede reservar en el pasado"),
    ],
)
def test_entradas_invalidas_422_y_sin_sms(cliente, buzon_sms, cambios, detalle):
    r = cliente.post("/citas", json=solicitud(**cambios))
    assert r.status_code == 422
    assert r.json() == {"detail": detalle}
    assert buzon_sms.mensajes() == []


def test_dos_citas_cardiologia_a_1000_y_1015_van_a_la_misma_profesional(cliente):
    """Comportamiento heredado extraño: comprueba igualdad de inicios, no solapamiento."""
    primero = dia_laborable(hora=10)
    segundo = dia_laborable(hora=10, minuto=15)
    a = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=primero.isoformat())
    )
    b = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=segundo.isoformat())
    )
    assert a.status_code == b.status_code == 201
    assert a.json()["profesional"] == b.json()["profesional"] == "Dra. Lucía Ferrer"
