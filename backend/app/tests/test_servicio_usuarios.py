"""Pruebas corregidas de usuarios (requieren actor)."""

from unittest.mock import MagicMock
import pytest

from app.nucleo.excepciones import ConflictError, NotFoundError
from app.servicios.servicio_usuarios import ServicioUsuarios


def _actor():
    a = MagicMock()
    a.perfil = MagicMock(nombre="ADMIN_RRHH")
    a.id_usuario = 1
    return a


def test_obtener_usuario_no_encontrado():
    db = MagicMock()
    svc = ServicioUsuarios(db)
    svc.repo = MagicMock()
    svc.repo.get_by_id.return_value = None

    with pytest.raises(NotFoundError, match="Usuario no encontrado"):
        svc.obtener(999, _actor())


def test_obtener_usuario_ok():
    db = MagicMock()
    svc = ServicioUsuarios(db)
    svc.repo = MagicMock()
    usuario = MagicMock()
    svc.repo.get_by_id.return_value = usuario

    with pytest.MonkeyPatch.context() as mp:
        mp.setattr("app.servicios.servicio_usuarios.to_usuario_public", lambda u: u)
        result = svc.obtener(1, _actor())
        assert result is usuario


def test_crear_correo_duplicado():
    db = MagicMock()
    svc = ServicioUsuarios(db)
    svc.repo = MagicMock()
    svc.repo.get_by_correo.return_value = MagicMock()

    body = MagicMock()
    body.correo = "existente@test.com"
    body.rol = "EMPLEADO"

    with pytest.raises(ConflictError, match="correo ya está registrado"):
        svc.crear(body, _actor())
