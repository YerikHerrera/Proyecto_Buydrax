"""Repositorios alineados a la implementación real (session.get / execute)."""
from unittest.mock import MagicMock
from app.repositorios.repositorio_empleados import RepositorioEmpleados
from app.repositorios.repositorio_usuarios import RepositorioUsuarios
from app.repositorios.repositorio_empresas import RepositorioEmpresas

def test_empleados_get_inexistente():
    db = MagicMock()
    db.get.return_value = None
    assert RepositorioEmpleados(db).get_by_id(999) is None

def test_empleados_get_existente():
    emp = MagicMock()
    db = MagicMock()
    db.get.return_value = emp
    assert RepositorioEmpleados(db).get_by_id(10) is emp

def test_usuarios_get_by_correo():
    user = MagicMock()
    db = MagicMock()
    db.execute.return_value.unique.return_value.scalar_one_or_none.return_value = user
    assert RepositorioUsuarios(db).get_by_correo("a@b.com") is user

def test_empresas_get_by_dominio():
    emp = MagicMock()
    db = MagicMock()
    db.execute.return_value.scalar_one_or_none.return_value = emp
    assert RepositorioEmpresas(db).get_by_dominio("colcenter.com") is emp
