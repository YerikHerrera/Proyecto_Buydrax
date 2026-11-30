"""Asistencias — métodos reales."""
from unittest.mock import MagicMock
import pytest
from app.nucleo.excepciones import NotFoundError
from app.servicios.servicio_asistencias import ServicioAsistencias

def test_obtener_no_encontrada():
    svc = ServicioAsistencias(MagicMock())
    svc.repo = MagicMock()
    svc.repo.get_asistencia.return_value = None
    with pytest.raises(NotFoundError, match="Asistencia no encontrada"):
        svc.obtener(999)

def test_obtener_ok():
    svc = ServicioAsistencias(MagicMock())
    svc.repo = MagicMock()
    obj = MagicMock()
    svc.repo.get_asistencia.return_value = obj
    assert svc.obtener(1) is obj

def test_listar_empleado():
    svc = ServicioAsistencias(MagicMock())
    svc.repo = MagicMock()
    svc.repo.listar_asistencias_empleado.return_value = [MagicMock()]
    assert len(svc.listar_empleado(1)) == 1
