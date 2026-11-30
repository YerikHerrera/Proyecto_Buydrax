"""Préstamos — método real."""
from unittest.mock import MagicMock
import pytest
from app.nucleo.excepciones import NotFoundError
from app.servicios.servicio_prestamos import ServicioPrestamos

def test_obtener_no_encontrado():
    svc = ServicioPrestamos(MagicMock())
    svc.repo = MagicMock()
    svc.repo.get_prestamo.return_value = None
    with pytest.raises(NotFoundError):
        svc.obtener(1)
