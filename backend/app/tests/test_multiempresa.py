"""Aislamiento multiempresa — casos que no entran a Pydantic."""
from unittest.mock import MagicMock
import pytest
from app.nucleo.excepciones import AuthorizationError
from app.servicios.servicio_empresas import ServicioEmpresas

def test_listar_sin_permiso_ni_empresa():
    actor = MagicMock()
    actor.perfil = MagicMock(nombre="EMPLEADO")
    actor.id_empresa = None
    svc = ServicioEmpresas(MagicMock())
    with pytest.raises(AuthorizationError):
        svc.listar(actor)

def test_listar_admin_sin_id_empresa():
    actor = MagicMock()
    actor.perfil = MagicMock(nombre="ADMIN_RRHH")
    actor.id_empresa = None
    svc = ServicioEmpresas(MagicMock())
    with pytest.raises(AuthorizationError):
        svc.listar(actor)
