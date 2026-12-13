"""Cancelación, historial y catálogo observados en el servicio heredado."""

from datetime import timedelta

from tests.caracterizacion.conftest import dia_laborable, solicitud


def _reservar(cliente, **cambios):
    respuesta = cliente.post("/citas", json=solicitud(**cambios))
    assert respuesta.status_code == 201
    return respuesta.json()


def test_cancelar_con_antelacion_devuelve_204_y_sms(cliente, buzon_sms):
    cita = _reservar(cliente)
    respuesta = cliente.delete(f"/citas/{cita['id']}")
    assert respuesta.status_code == 204
    assert respuesta.content == b""
    sms = buzon_sms.mensajes()
    assert len(sms) == 2
    assert sms[1]["asunto"] == "Cita cancelada"
    fecha = dia_laborable()
    assert sms[1]["texto"] == (
        f"ReservaSalud: se ha cancelado su cita de dermatologia "
        f"del {fecha:%d/%m/%Y} a las {fecha:%H:%M}. Ref. 1"
    )


def test_cancelar_dos_veces_409(cliente):
    cita = _reservar(cliente)
    assert cliente.delete(f"/citas/{cita['id']}").status_code == 204
    r = cliente.delete(f"/citas/{cita['id']}")
    assert r.status_code == 409
    assert r.json() == {"detail": "La cita ya estaba cancelada"}


def test_cancelar_cita_inexistente_404(cliente):
    r = cliente.delete("/citas/99999")
    assert r.status_code == 404
    assert r.json() == {"detail": "La cita no existe"}


def test_cancelar_libera_hueco(cliente):
    inicio = dia_laborable().isoformat()
    a = _reservar(cliente, inicio=inicio)
    b = _reservar(cliente, telefono="600111333", inicio=inicio)
    assert a["profesional"] != b["profesional"]
    assert cliente.delete(f"/citas/{a['id']}").status_code == 204
    c = _reservar(cliente, telefono="600111444", inicio=inicio)
    assert c["profesional"] == a["profesional"]


def test_historial_ordenado_y_con_estado(cliente):
    inicio = dia_laborable(hora=11)
    segundo = inicio + timedelta(days=1)
    if segundo.weekday() >= 5:
        segundo = segundo + timedelta(days=7 - segundo.weekday())
    a = _reservar(cliente, inicio=segundo.isoformat())
    b = _reservar(cliente, inicio=inicio.isoformat())
    assert cliente.delete(f"/citas/{b['id']}").status_code == 204
    r = cliente.get("/pacientes/%2B34600111222/citas")
    assert r.status_code == 200
    assert [c["id"] for c in r.json()] == [b["id"], a["id"]]
    assert [c["estado"] for c in r.json()] == ["cancelada", "activa"]


def test_historial_telefono_desconocido_vacio(cliente):
    r = cliente.get("/pacientes/600999999/citas")
    assert r.status_code == 200
    assert r.json() == []


def test_catalogo_tres_especialidades_y_duraciones(cliente):
    r = cliente.get("/especialidades")
    assert r.status_code == 200
    assert r.json() == [
        {"especialidad": "cardiologia", "duracion_min": 45},
        {"especialidad": "dermatologia", "duracion_min": 30},
        {"especialidad": "medicina_general", "duracion_min": 30},
    ]
