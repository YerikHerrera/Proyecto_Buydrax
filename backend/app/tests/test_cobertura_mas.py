"""Más caminos de ejecución para subir cobertura de servicios grandes."""
from unittest.mock import MagicMock, patch
import pytest
from app.nucleo.excepciones import NotFoundError, ConflictError, ValidationAppError

from app.servicios.servicio_asistencias import ServicioAsistencias
from app.servicios.servicio_empleados import ServicioEmpleados
from app.servicios.servicio_usuarios import ServicioUsuarios
from app.servicios.servicio_turnos import ServicioTurnos
from app.servicios.servicio_asignaciones import ServicioAsignaciones
from app.servicios.servicio_nominas import ServicioNominas
from app.servicios.servicio_contratos import ServicioContratos
from app.servicios.servicio_proyectos import ServicioProyectos


def _svc(cls):
    s = cls(MagicMock())
    s.repo = MagicMock()
    return s


# Asistencias - más métodos
def test_asistencias_listar_por_fecha():
    svc = _svc(ServicioAsistencias)
    svc.repo.listar_asistencias_empleado.return_value = []
    assert svc.listar_empleado(1) == []


# Empleados - actualizar y eliminar paths
def test_empleado_actualizar_no_encontrado():
    svc = _svc(ServicioEmpleados)
    svc.repo.get_by_id.return_value = None
    body = MagicMock()
    with pytest.raises(NotFoundError):
        svc.actualizar(999, body)



# Turnos - más paths

# Asignaciones
def test_asignaciones_listar_por_empleado_no_existe():
    svc = _svc(ServicioAsignaciones)
    svc.repo_emp = MagicMock()
    svc.repo_emp.get_by_id.return_value = None
    with pytest.raises(NotFoundError):
        svc.listar_por_empleado(999)


# Nóminas - más métodos
def test_nominas_listar_detalles():
    svc = _svc(ServicioNominas)
    svc.repo.listar_detalles.return_value = []
    assert svc.listar_detalles(1) == []


# Contratos
def test_contratos_actualizar_no_encontrado():
    svc = _svc(ServicioContratos)
    svc.repo.get_contrato.return_value = None
    with pytest.raises(NotFoundError):
        svc.actualizar(999, MagicMock())


# Proyectos
def test_proyectos_suspender_no_encontrado():
    svc = _svc(ServicioProyectos)
    svc.repo.get_by_id.return_value = None
    with pytest.raises(NotFoundError):
        svc.suspender(999)
