"""Certificaciones — métodos reales."""
from unittest.mock import MagicMock
import pytest
from app.nucleo.excepciones import NotFoundError
from app.servicios.servicio_certificaciones import ServicioCertificaciones

def test_obtener_no_encontrada():
    svc = ServicioCertificaciones(MagicMock())
    svc.repo = MagicMock()
    svc.repo.get_certificacion.return_value = None
    with pytest.raises(NotFoundError, match="Certificación no encontrada"):
        svc.obtener(999)

def test_listar():
    svc = ServicioCertificaciones(MagicMock())
    svc.repo = MagicMock()
    svc.repo.listar_certificaciones.return_value = [MagicMock(), MagicMock()]
    assert len(svc.listar(1)) == 2
