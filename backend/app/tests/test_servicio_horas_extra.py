"""Horas extra — método real."""
from unittest.mock import MagicMock
import pytest
from app.nucleo.excepciones import NotFoundError
from app.servicios.servicio_horas_extra import ServicioHorasExtra

def test_obtener_no_encontrada():
    svc = ServicioHorasExtra(MagicMock())
    svc.repo = MagicMock()
    svc.repo.get_hora_extra.return_value = None
    with pytest.raises(NotFoundError):
        svc.obtener(999)
