"""Pruebas de servicios fortalecidas (Fase 3)."""

from unittest.mock import MagicMock, patch
import pytest

from app.nucleo.excepciones import AuthenticationError, AuthorizationError, ConflictError, NotFoundError
from app.servicios.servicio_autenticacion import ServicioAutenticacion
from app.servicios.servicio_empleados import ServicioEmpleados
from app.servicios.servicio_empresas import ServicioEmpresas
from app.esquemas.autenticacion import LoginRequest
from app.esquemas.empresa import EmpresaCreate


def _actor(rol="EMPRESA"):
    a = MagicMock()
    a.perfil = MagicMock(nombre=rol)
    a.id_empresa = 1
    return a


def test_login_usuario_inexistente():
    svc = ServicioAutenticacion(MagicMock())
    svc.repo = MagicMock()
    svc.repo.get_by_correo.return_value = None
    with pytest.raises(AuthenticationError, match="Credenciales inválidas"):
        svc.login(LoginRequest(correo="no@existe.com", contrasena="x"))


def test_login_usuario_inactivo():
    usuario = MagicMock(estado=False)
    svc = ServicioAutenticacion(MagicMock())
    svc.repo = MagicMock()
    svc.repo.get_by_correo.return_value = usuario
    with pytest.raises(AuthenticationError, match="Usuario deshabilitado"):
        svc.login(LoginRequest(correo="a@b.com", contrasena="x"))


def test_login_contrasena_incorrecta():
    usuario = MagicMock(estado=True, password_encriptado="hash")
    svc = ServicioAutenticacion(MagicMock())
    svc.repo = MagicMock()
    svc.repo.get_by_correo.return_value = usuario
    with patch("app.servicios.servicio_autenticacion.verify_password", return_value=False):
        with pytest.raises(AuthenticationError, match="Credenciales inválidas"):
            svc.login(LoginRequest(correo="ok@empresa.com", contrasena="mala"))


def test_empleado_obtener_inexistente():
    svc = ServicioEmpleados(MagicMock())
    svc.repo = MagicMock()
    svc.repo.get_by_id.return_value = None
    with pytest.raises(NotFoundError, match="Empleado no encontrado"):
        svc.obtener(999)


def test_empleado_crear_documento_duplicado():
    svc = ServicioEmpleados(MagicMock())
    svc.repo = MagicMock()
    svc.repo.get_by_documento.return_value = MagicMock()
    body = MagicMock()
    body.numero_documento = "123"
    body.id_usuario = 1
    body.model_dump.return_value = {}
    with pytest.raises(ConflictError, match="Número de documento ya registrado"):
        svc.crear(body)


def test_empresas_listar_sin_permiso():
    actor = MagicMock()
    actor.perfil = MagicMock(nombre="EMPLEADO")
    actor.id_empresa = None
    svc = ServicioEmpresas(MagicMock())
    with pytest.raises(AuthorizationError):
        svc.listar(actor)


def test_empresas_crear_dominio_duplicado():
    svc = ServicioEmpresas(MagicMock())
    svc.repo = MagicMock()
    svc.repo.get_by_dominio.return_value = MagicMock()
    with pytest.raises(ConflictError, match="ya está registrado"):
        svc.crear(EmpresaCreate(nombre="Test", dominio="test.com"), _actor("EMPRESA"))


def test_empresas_crear_ok_verifica_datos():
    svc = ServicioEmpresas(MagicMock())
    svc.repo = MagicMock()
    svc.repo.get_by_dominio.return_value = None
    with patch("app.servicios.servicio_empresas.EmpresaPublic.model_validate") as mock_val:
        mock_val.return_value = MagicMock()
        svc.crear(EmpresaCreate(nombre="Nueva", dominio="nueva.com"), _actor("EMPRESA"))
        svc.repo.add.assert_called_once()
        svc.repo.commit.assert_called_once()
