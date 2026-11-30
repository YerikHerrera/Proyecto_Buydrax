"""Novedades — métodos reales."""
from unittest.mock import MagicMock
import pytest
from app.nucleo.excepciones import NotFoundError
from app.servicios.servicio_novedades import ServicioNovedades

def test_obtener_no_encontrada():
    svc = ServicioNovedades(MagicMock())
    svc.repo = MagicMock()
    svc.repo.get_novedad.return_value = None
    with pytest.raises(NotFoundError):
        svc.obtener(999)

def test_listar_empleado():
    svc = ServicioNovedades(MagicMock())
    svc.repo = MagicMock()
    svc.repo.listar_novedades_empleado.return_value = [MagicMock()]
    assert len(svc.listar_empleado(1)) == 1
