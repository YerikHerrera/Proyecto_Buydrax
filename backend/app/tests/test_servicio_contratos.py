"""Contratos — métodos reales."""
from unittest.mock import MagicMock
import pytest
from app.nucleo.excepciones import NotFoundError
from app.servicios.servicio_contratos import ServicioContratos

def test_obtener_no_encontrado():
    svc = ServicioContratos(MagicMock())
    svc.repo = MagicMock()
    svc.repo.get_contrato.return_value = None
    with pytest.raises(NotFoundError, match="Contrato no encontrado"):
        svc.obtener(999)

def test_listar_empleado():
    svc = ServicioContratos(MagicMock())
    svc.repo = MagicMock()
    svc.repo.listar_contratos_empleado.return_value = [MagicMock()]
    assert len(svc.listar_empleado(1)) == 1
