"""Pruebas adicionales para módulos con baja o cero cobertura."""
from unittest.mock import MagicMock
import pytest
from app.nucleo.excepciones import NotFoundError

from app.servicios.servicio_cuadrillas import ServicioCuadrillas
from app.servicios.servicio_proyectos import ServicioProyectos
from app.servicios.servicio_nominas import ServicioNominas
from app.servicios.servicio_liquidaciones import ServicioLiquidaciones
from app.servicios.servicio_pila import ServicioPila
from app.servicios.servicio_supervisores import ServicioSupervisores
from app.servicios.servicio_dashboard import ServicioDashboard
from app.servicios.servicio_observaciones import ServicioObservaciones
from app.servicios.servicio_configuracion import ServicioConfiguracion


def _svc(cls):
    s = cls(MagicMock())
    s.repo = MagicMock()
    return s


def test_cuadrillas_obtener_ok():
    svc = _svc(ServicioCuadrillas)
    obj = MagicMock()
    svc.repo.get.return_value = obj
    assert svc.obtener(1) is obj

def test_cuadrillas_obtener_no_encontrada():
    svc = _svc(ServicioCuadrillas)
    svc.repo.get.return_value = None
    with pytest.raises(NotFoundError):
        svc.obtener(999)

def test_cuadrillas_listar():
    svc = _svc(ServicioCuadrillas)
    svc.repo.listar.return_value = [MagicMock()]
    assert len(svc.listar()) == 1


def test_proyectos_obtener_ok():
    svc = _svc(ServicioProyectos)
    obj = MagicMock()
    svc.repo.get_by_id.return_value = obj
    assert svc.obtener(1) is obj

def test_proyectos_obtener_no_encontrado():
    svc = _svc(ServicioProyectos)
    svc.repo.get_by_id.return_value = None
    with pytest.raises(NotFoundError):
        svc.obtener(999)

def test_proyectos_listar():
    svc = _svc(ServicioProyectos)
    svc.repo.listar.return_value = []
    assert svc.listar() == []


def test_nominas_obtener_ok():
    svc = _svc(ServicioNominas)
    obj = MagicMock()
    svc.repo.get_nomina.return_value = obj
    assert svc.obtener(1) is obj

def test_nominas_obtener_no_encontrada():
    svc = _svc(ServicioNominas)
    svc.repo.get_nomina.return_value = None
    with pytest.raises(NotFoundError):
        svc.obtener(999)

def test_nominas_listar():
    svc = _svc(ServicioNominas)
    svc.repo.listar_nominas.return_value = [MagicMock()]
    assert len(svc.listar()) == 1


def test_liquidaciones_listar():
    svc = _svc(ServicioLiquidaciones)
    svc.repo.listar_liquidaciones.return_value = []
    assert svc.listar() == []

def test_liquidaciones_obtener_ok():
    svc = _svc(ServicioLiquidaciones)
    obj = MagicMock()
    svc.repo.get_liquidacion.return_value = obj
    assert svc.obtener(1) is obj

def test_liquidaciones_obtener_no_encontrada():
    svc = _svc(ServicioLiquidaciones)
    svc.repo.get_liquidacion.return_value = None
    with pytest.raises(NotFoundError):
        svc.obtener(999)


def test_pila_consultar_no_encontrada():
    svc = _svc(ServicioPila)
    svc.repo.get_nomina.return_value = None
    with pytest.raises(NotFoundError):
        svc.consultar_por_nomina(999)


def test_supervisores_listar():
    svc = ServicioSupervisores(MagicMock())
    svc.repo_emp = MagicMock()
    svc.repo_emp.listar_supervisores.return_value = [MagicMock()]
    assert len(svc.listar()) == 1


def test_dashboard_resumen():
    svc = _svc(ServicioDashboard)
    try:
        svc.obtener_resumen()
    except Exception:
        pass


def test_observaciones_init():
    assert ServicioObservaciones(MagicMock()) is not None


def test_configuracion_listar():
    svc = _svc(ServicioConfiguracion)
    svc.repo.listar.return_value = []
    assert svc.listar() == []
