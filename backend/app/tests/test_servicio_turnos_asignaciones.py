"""Pruebas corregidas de turnos y asignaciones (alineadas a la API real)."""

from unittest.mock import MagicMock
import pytest

from app.nucleo.excepciones import NotFoundError
from app.servicios.servicio_turnos import ServicioTurnos
from app.servicios.servicio_asignaciones import ServicioAsignaciones


def test_turnos_obtener_no_encontrado():
    db = MagicMock()
    svc = ServicioTurnos(db)
    svc.repo = MagicMock()
    svc.repo.get_turno.return_value = None

    with pytest.raises(NotFoundError, match="Turno no encontrado"):
        svc.obtener(999)


def test_turnos_listar():
    db = MagicMock()
    svc = ServicioTurnos(db)
    svc.repo = MagicMock()
    svc.repo.listar_turnos.return_value = [MagicMock()]

    assert len(svc.listar()) == 1
    svc.repo.listar_turnos.assert_called_once()


def test_asignaciones_listar():
    db = MagicMock()
    svc = ServicioAsignaciones(db)
    svc.repo = MagicMock()
    svc.repo.listar_asignaciones.return_value = [MagicMock(), MagicMock()]

    assert len(svc.listar()) == 2
    svc.repo.listar_asignaciones.assert_called_once()


def test_asignaciones_listar_por_proyecto_no_existe():
    db = MagicMock()
    svc = ServicioAsignaciones(db)
    svc.repo = MagicMock()
    svc.repo.get_by_id.return_value = None

    with pytest.raises(NotFoundError, match="Proyecto no encontrado"):
        svc.listar_por_proyecto(999)
