"""Viáticos — métodos reales."""
from unittest.mock import MagicMock
import pytest
from app.nucleo.excepciones import NotFoundError
from app.servicios.servicio_viaticos import ServicioViaticos

def test_obtener_no_encontrado():
    svc = ServicioViaticos(MagicMock())
    svc.repo = MagicMock()
    svc.repo.get_viatico.return_value = None
    with pytest.raises(NotFoundError):
        svc.obtener(999)

def test_listar_empleado():
    svc = ServicioViaticos(MagicMock())
    svc.repo = MagicMock()
    svc.repo.listar_viaticos_empleado.return_value = []
    assert svc.listar_empleado(1) == []
