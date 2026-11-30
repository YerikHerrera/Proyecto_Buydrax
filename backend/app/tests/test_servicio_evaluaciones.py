"""Evaluaciones — métodos reales."""
from unittest.mock import MagicMock
import pytest
from app.nucleo.excepciones import NotFoundError
from app.servicios.servicio_evaluaciones import ServicioEvaluaciones

def test_obtener_evaluacion_no_encontrada():
    svc = ServicioEvaluaciones(MagicMock())
    svc.repo = MagicMock()
    svc.repo.get_evaluacion.return_value = None
    with pytest.raises(NotFoundError, match="Evaluación no encontrada"):
        svc.obtener_evaluacion(999)

def test_listar_evaluaciones():
    svc = ServicioEvaluaciones(MagicMock())
    svc.repo = MagicMock()
    svc.repo.listar_evaluaciones.return_value = [MagicMock()]
    assert len(svc.listar_evaluaciones(1)) == 1
