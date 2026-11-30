"""Solicitudes — métodos reales."""
from unittest.mock import MagicMock
import pytest
from app.nucleo.excepciones import NotFoundError
from app.servicios.servicio_solicitudes import ServicioSolicitudes

def test_obtener_no_encontrada():
    svc = ServicioSolicitudes(MagicMock())
    svc.repo = MagicMock()
    svc.repo.get_solicitud.return_value = None
    with pytest.raises(NotFoundError):
        svc.obtener(999)

def test_listar():
    svc = ServicioSolicitudes(MagicMock())
    svc.repo = MagicMock()
    svc.repo.listar_solicitudes.return_value = [MagicMock()]
    assert len(svc.listar()) == 1
