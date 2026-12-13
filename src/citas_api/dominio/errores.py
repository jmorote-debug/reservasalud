"""Errores de dominio independientes de HTTP."""


class ErrorDeDominio(Exception):
    """Base de los errores de negocio."""


class DatosNoValidos(ErrorDeDominio):
    """Datos de reserva no válidos (422)."""


class SinDisponibilidad(ErrorDeDominio):
    """No hay profesional disponible (409)."""


class CitaNoEncontrada(ErrorDeDominio):
    """La cita no existe (404)."""


class OperacionNoPermitida(ErrorDeDominio):
    """Operación incompatible con la cita (409)."""
