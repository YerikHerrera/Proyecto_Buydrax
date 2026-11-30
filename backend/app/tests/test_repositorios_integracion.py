"""Pruebas de integración de repositorios con SQLite (Fase 4)."""

from datetime import date
from decimal import Decimal

from app.repositorios.repositorio_empleados import RepositorioEmpleados
from app.modelos.negocio.empleado_expediente import Empleado
from app.modelos.usuario import Usuario
from app.modelos.empresa import Empresa


def test_empleado_crear_y_consultar(db_session):
    empresa = Empresa(nombre="Empresa A", dominio="empresa-a.com", tipo="EMPRESA", activo=True)
    db_session.add(empresa)
    db_session.flush()

    usuario = Usuario(
        nombres="Juan",
        apellidos="Pérez",
        correo="juan@empresa-a.com",
        password_encriptado="hash",
        estado=True,
    )
    db_session.add(usuario)
    db_session.flush()

    repo = RepositorioEmpleados(db_session)
    emp = Empleado(
        id_usuario=usuario.id_usuario,
        tipo_documento="CC",
        numero_documento="123456",
        fecha_nacimiento=date(1990, 1, 1),
        calle="Calle 1",
        ciudad="Bogotá",
        telefono="3001234567",
        cargo="Obrero",
        fecha_ingreso=date(2026, 1, 1),
        salario=Decimal("1500000"),
        estado_laboral="ACTIVO",
        forma_pago="TRANSFERENCIA",
    )
    creado = repo.crear(emp)
    db_session.commit()

    encontrado = repo.get_by_id(creado.id_empleado)
    assert encontrado is not None
    assert encontrado.numero_documento == "123456"
    assert encontrado.cargo == "Obrero"


def test_empleado_inexistente(db_session):
    repo = RepositorioEmpleados(db_session)
    assert repo.get_by_id(99999) is None


def test_listar_empleados_vacio(db_session):
    repo = RepositorioEmpleados(db_session)
    result = repo.listar(documento=None, estado=None, supervisor=None, dominio=None, skip=0, limit=10)
    assert result == []
