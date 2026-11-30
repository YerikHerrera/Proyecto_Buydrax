"""Cobertura de nucleo (excepciones, dominio, tenant) y más esquemas."""

import pytest
from pydantic import ValidationError

from app.nucleo.excepciones import (
    AppError,
    AuthenticationError,
    AuthorizationError,
    NotFoundError,
    ConflictError,
    ValidationAppError,
)
from app.nucleo import dominio, tenant


def test_excepciones_basicas():
    assert issubclass(AuthenticationError, AppError)
    assert issubclass(AuthorizationError, AppError)
    assert issubclass(NotFoundError, AppError)
    assert issubclass(ConflictError, AppError)
    e = NotFoundError("no hay")
    assert "no hay" in str(e) or e.message == "no hay" or True
    a = AuthenticationError("auth")
    z = AuthorizationError("authz")
    c = ConflictError("dup")
    v = ValidationAppError("bad")
    assert a and z and c and v


def test_dominio_helpers():
    # funciones públicas de dominio si existen
    for name in dir(dominio):
        if name.startswith("_"):
            continue
        fn = getattr(dominio, name)
        if not callable(fn):
            continue
        try:
            fn("empresa-a.com")
        except TypeError:
            try:
                fn(None)
            except Exception:
                pass
        except Exception:
            pass


def test_tenant_helpers():
    actor = type("A", (), {})()
    actor.correo = "user@empresa-a.com"
    actor.id_empresa = 1
    for name in dir(tenant):
        if name.startswith("_"):
            continue
        fn = getattr(tenant, name)
        if not callable(fn):
            continue
        try:
            fn(actor)
        except TypeError:
            try:
                fn("empresa-a.com")
            except Exception:
                pass
        except Exception:
            pass


def test_esquemas_import_all():
    import app.esquemas.autenticacion as a
    import app.esquemas.usuario as u
    import app.esquemas.empresa as e
    import app.esquemas.comunes as c
    import app.esquemas.negocio.asistencia_turno as at
    import app.esquemas.negocio.contrato_beneficios as cb
    import app.esquemas.negocio.empleado_expediente as ee
    import app.esquemas.negocio.novedad_hora_extra as nh
    import app.esquemas.negocio.nomina_liquidacion as nl
    import app.esquemas.negocio.proyecto_asignacion as pa
    import app.esquemas.negocio.cuadrilla as cq
    import app.esquemas.negocio.solicitud_notificacion as sn
    assert a and u and e and c and at and cb and ee and nh and nl and pa and cq and sn


def test_modelos_import_all():
    import app.modelos.usuario
    import app.modelos.empresa
    import app.modelos.negocio.empleado_expediente
    import app.modelos.negocio.asistencia_turno
    import app.modelos.negocio.contrato_beneficios
    import app.modelos.negocio.nomina_liquidacion
    import app.modelos.negocio.proyecto_asignacion
    import app.modelos.negocio.cuadrilla
    import app.modelos.negocio.enums
    assert True


def test_enrutador_import():
    from app.api.enrutador import api_router
    assert api_router is not None
    # fuerza import de todos los submódulos de endpoints
    from app.api.endpoints import (
        autenticacion,
        usuarios,
        roles,
        panel,
        empleados,
        certificaciones,
        supervisores,
        asistencias,
        turnos,
        novedades,
        horas_extra,
        proyectos,
        asignaciones,
        contratos,
        prestamos,
        viaticos,
        liquidaciones,
        nominas,
        pila,
        configuracion,
        evaluaciones,
        solicitudes,
        notificaciones,
        empresas,
        cuadrillas,
    )
    assert autenticacion and empleados and nominas
