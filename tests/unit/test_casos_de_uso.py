"""Pruebas deterministas de dominio y aplicación sin Docker."""

from datetime import datetime, timedelta

import pytest

from citas_api.aplicacion.citas import CancelarCita, ConsultarHistorial, ReservarCita
from citas_api.dominio.errores import (
    CitaNoEncontrada,
    DatosNoValidos,
    OperacionNoPermitida,
    SinDisponibilidad,
)
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria

AHORA = datetime(2026, 11, 23, 9, 0)  # lunes
LUNES_10 = "2026-11-30T10:00:00"


@pytest.fixture
def repo():
    return RepositorioEnMemoria()


@pytest.fixture
def espia():
    return NotificadorEspia()


@pytest.fixture
def reservar(repo, espia):
    return ReservarCita(repo, espia, RelojFijo(AHORA))


def test_reserva_asigna_primer_profesional_y_notifica(reservar, espia):
    cita = reservar("Paciente Uno", "600 111 222", "dermatologia", LUNES_10)
    assert (cita.id, cita.profesional.nombre) == (1, "Dr. Pablo Santos")
    assert cita.fin == datetime(2026, 11, 30, 10, 30)
    assert espia.enviados == [
        (
            "600111222",
            "Cita confirmada",
            "ReservaSalud: cita de dermatologia el 30/11/2026 a las 10:00"
            " con Dr. Pablo Santos. Ref. 1",
        )
    ]


def test_segunda_reserva_a_la_misma_hora_pasa_a_siguiente(reservar):
    reservar("A", "600111222", "dermatologia", LUNES_10)
    assert reservar("B", "600111333", "dermatologia", LUNES_10).profesional.id == 5


def test_sin_profesionales_libres_409_sin_sms_extra(reservar, espia):
    reservar("A", "600111222", "dermatologia", LUNES_10)
    reservar("B", "600111333", "dermatologia", LUNES_10)
    with pytest.raises(SinDisponibilidad, match="No hay profesionales libres"):
        reservar("C", "600111444", "dermatologia", LUNES_10)
    assert len(espia.enviados) == 2


def test_cancelar_cita_inexistente(repo, espia):
    with pytest.raises(CitaNoEncontrada, match="La cita no existe"):
        CancelarCita(repo, espia, RelojFijo(AHORA))(9000)
    assert espia.enviados == []


def test_cancelar_cita_pasada(repo, espia, reservar):
    cita = reservar("A", "600111222", "dermatologia", LUNES_10)
    with pytest.raises(OperacionNoPermitida, match="La cita ya ha pasado"):
        CancelarCita(repo, espia, RelojFijo(datetime(2026, 12, 1, 10, 0)))(cita.id)


@pytest.mark.parametrize(
    ("diferencia", "permitida"),
    [
        (timedelta(hours=24, minutes=1), True),
        (timedelta(hours=24), True),
        (timedelta(hours=23, minutes=59), False),
    ],
    ids=["24h+1m", "exactamente-24h", "23h59m"],
)
def test_limite_cancelacion_24h(repo, espia, reservar, diferencia, permitida):
    cita = reservar("A", "600111222", "dermatologia", LUNES_10)
    reloj = RelojFijo(cita.inicio - diferencia)
    cancelar = CancelarCita(repo, espia, reloj)
    if permitida:
        cancelar(cita.id)
        assert repo.obtener(cita.id).estado == "cancelada"
    else:
        with pytest.raises(OperacionNoPermitida, match="24 horas"):
            cancelar(cita.id)
        assert repo.obtener(cita.id).estado == "activa"


def test_cancelar_dos_veces(repo, espia, reservar):
    cita = reservar("A", "600111222", "dermatologia", LUNES_10)
    caso = CancelarCita(repo, espia, RelojFijo(AHORA))
    caso(cita.id)
    with pytest.raises(OperacionNoPermitida, match="ya estaba cancelada"):
        caso(cita.id)


def test_cancelar_libera_hueco(repo, espia, reservar):
    primera = reservar("A", "600111222", "dermatologia", LUNES_10)
    segunda = reservar("B", "600111333", "dermatologia", LUNES_10)
    CancelarCita(repo, espia, RelojFijo(AHORA))(primera.id)
    tercera = reservar("C", "600111444", "dermatologia", LUNES_10)
    assert tercera.profesional.id == primera.profesional.id != segunda.profesional.id


def test_historial_normaliza_espacios(repo, reservar):
    cita = reservar("A", "600 111 222", "dermatologia", LUNES_10)
    historial = ConsultarHistorial(repo)
    assert [c.id for c in historial("600 111 222")] == [cita.id]


def test_validacion_especialidad_no_envia_sms(reservar, espia):
    with pytest.raises(DatosNoValidos, match="Especialidad desconocida"):
        reservar("A", "600111222", "odontologia", LUNES_10)
    assert espia.enviados == []


def test_reservar_cardio_1015_hereda_solapamiento_no_detectado(reservar):
    a = reservar("A", "600111222", "cardiologia", "2026-11-30T10:00:00")
    b = reservar("B", "600111333", "cardiologia", "2026-11-30T10:15:00")
    assert a.profesional.id == b.profesional.id
