"""Pruebas adicionales verificadas contra nombres reales de métodos."""
from unittest.mock import MagicMock
import pytest
from app.nucleo.excepciones import NotFoundError

from app.servicios.servicio_asistencias import ServicioAsistencias
from app.servicios.servicio_empleados import ServicioEmpleados
from app.servicios.servicio_turnos import ServicioTurnos
from app.servicios.servicio_asignaciones import ServicioAsignaciones
from app.servicios.servicio_nominas import ServicioNominas
from app.servicios.servicio_contratos import ServicioContratos
from app.servicios.servicio_proyectos import ServicioProyectos
from app.servicios.servicio_cuadrillas import ServicioCuadrillas
from app.servicios.servicio_usuarios import ServicioUsuarios
from app.servicios.servicio_certificaciones import ServicioCertificaciones
from app.servicios.servicio_evaluaciones import ServicioEvaluaciones
from app.servicios.servicio_horas_extra import ServicioHorasExtra
from app.servicios.servicio_viaticos import ServicioViaticos
from app.servicios.servicio_solicitudes import ServicioSolicitudes
from app.servicios.servicio_prestamos import ServicioPrestamos
from app.servicios.servicio_notificaciones import ServicioNotificaciones
from app.servicios.servicio_liquidaciones import ServicioLiquidaciones
from app.servicios.servicio_pila import ServicioPila
from app.servicios.servicio_supervisores import ServicioSupervisores
from app.servicios.servicio_configuracion import ServicioConfiguracion


def _svc(cls):
    s = cls(MagicMock())
    s.repo = MagicMock()
    return s


# ---------- Asistencias ----------
def test_asistencias_obtener_ok():
    svc = _svc(ServicioAsistencias)
    obj = MagicMock()
    svc.repo.get_asistencia.return_value = obj
    assert svc.obtener(5) is obj


# ---------- Empleados ----------
def test_empleados_obtener_ok():
    svc = _svc(ServicioEmpleados)
    obj = MagicMock()
    svc.repo.get_by_id.return_value = obj
    assert svc.obtener(1) is obj

def test_empleados_listar_historial_no_encontrado():
    svc = _svc(ServicioEmpleados)
    svc.repo.get_by_id.return_value = None
    with pytest.raises(NotFoundError):
        svc.listar_historial(999)


# ---------- Turnos ----------
def test_turnos_obtener_ok():
    svc = _svc(ServicioTurnos)
    obj = MagicMock()
    svc.repo.get_turno.return_value = obj
    assert svc.obtener(3) is obj

def test_turnos_listar():
    svc = _svc(ServicioTurnos)
    svc.repo.listar_turnos.return_value = [MagicMock()]
    assert len(svc.listar()) == 1


# ---------- Asignaciones ----------
def test_asignaciones_listar():
    svc = _svc(ServicioAsignaciones)
    svc.repo.listar_asignaciones.return_value = [MagicMock()]
    assert len(svc.listar()) == 1

def test_asignaciones_listar_por_proyecto_no_existe():
    svc = _svc(ServicioAsignaciones)
    svc.repo.get_by_id.return_value = None
    with pytest.raises(NotFoundError):
        svc.listar_por_proyecto(999)


# ---------- Nóminas ----------
def test_nominas_obtener_ok():
    svc = _svc(ServicioNominas)
    obj = MagicMock()
    svc.repo.get_nomina.return_value = obj
    assert svc.obtener(1) is obj

def test_nominas_listar():
    svc = _svc(ServicioNominas)
    svc.repo.listar_nominas.return_value = [MagicMock()]
    assert len(svc.listar()) == 1


# ---------- Contratos ----------
def test_contratos_obtener_ok():
    svc = _svc(ServicioContratos)
    obj = MagicMock()
    svc.repo.get_contrato.return_value = obj
    assert svc.obtener(1) is obj


# ---------- Proyectos ----------
def test_proyectos_obtener_ok():
    svc = _svc(ServicioProyectos)
    obj = MagicMock()
    svc.repo.get_by_id.return_value = obj
    assert svc.obtener(1) is obj


# ---------- Cuadrillas ----------
def test_cuadrillas_obtener_ok():
    svc = _svc(ServicioCuadrillas)
    obj = MagicMock()
    svc.repo.get.return_value = obj
    assert svc.obtener(1) is obj


# ---------- Certificaciones ----------
def test_certificaciones_obtener_ok():
    svc = _svc(ServicioCertificaciones)
    obj = MagicMock()
    svc.repo.get_certificacion.return_value = obj
    assert svc.obtener(1) is obj


# ---------- Evaluaciones ----------
def test_evaluaciones_obtener_ok():
    svc = _svc(ServicioEvaluaciones)
    obj = MagicMock()
    svc.repo.get_evaluacion.return_value = obj
    assert svc.obtener_evaluacion(1) is obj


# ---------- Horas extra ----------
def test_horas_extra_obtener_ok():
    svc = _svc(ServicioHorasExtra)
    obj = MagicMock()
    svc.repo.get_hora_extra.return_value = obj
    assert svc.obtener(1) is obj


# ---------- Viáticos ----------
def test_viaticos_obtener_ok():
    svc = _svc(ServicioViaticos)
    obj = MagicMock()
    svc.repo.get_viatico.return_value = obj
    assert svc.obtener(1) is obj


# ---------- Solicitudes ----------
def test_solicitudes_obtener_ok():
    svc = _svc(ServicioSolicitudes)
    obj = MagicMock()
    svc.repo.get_solicitud.return_value = obj
    assert svc.obtener(1) is obj


# ---------- Préstamos ----------
def test_prestamos_obtener_ok():
    svc = _svc(ServicioPrestamos)
    obj = MagicMock()
    svc.repo.get_prestamo.return_value = obj
    assert svc.obtener(1) is obj


# ---------- Notificaciones ----------
def test_notificaciones_obtener_ok():
    svc = _svc(ServicioNotificaciones)
    obj = MagicMock()
    svc.repo.get_notificacion.return_value = obj
    assert svc.obtener(1) is obj


# ---------- Liquidaciones ----------
def test_liquidaciones_obtener_ok():
    svc = _svc(ServicioLiquidaciones)
    obj = MagicMock()
    svc.repo.get_liquidacion.return_value = obj
    assert svc.obtener(1) is obj

def test_liquidaciones_listar():
    svc = _svc(ServicioLiquidaciones)
    svc.repo.listar_liquidaciones.return_value = []
    assert svc.listar() == []


# ---------- Pila ----------
def test_pila_consultar_no_encontrada():
    svc = _svc(ServicioPila)
    svc.repo.get_nomina.return_value = None
    with pytest.raises(NotFoundError):
        svc.consultar_por_nomina(999)


# ---------- Supervisores ----------
def test_supervisores_listar():
    svc = ServicioSupervisores(MagicMock())
    svc.repo_emp = MagicMock()
    svc.repo_emp.listar_supervisores.return_value = [MagicMock()]
    assert len(svc.listar()) == 1


# ---------- Configuración ----------
def test_configuracion_listar():
    svc = _svc(ServicioConfiguracion)
    svc.repo.listar.return_value = []
    assert svc.listar() == []
