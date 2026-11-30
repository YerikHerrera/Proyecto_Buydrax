"""Pruebas de esquemas fortalecidas (Fase 2)."""

from datetime import date, time
from decimal import Decimal
import pytest
from pydantic import ValidationError

from app.esquemas.autenticacion import LoginRequest, ResetPasswordRequest
from app.esquemas.usuario import UsuarioCreate
from app.esquemas.empresa import EmpresaCreate
from app.esquemas.negocio.contrato_beneficios import ContratoCreate
from app.esquemas.negocio.novedad_hora_extra import NovedadCreate
from app.esquemas.negocio.asistencia_turno import AsistenciaCreate


def test_login_correo_invalido():
    with pytest.raises(ValidationError):
        LoginRequest(correo="no-es-correo", contrasena="x")


def test_login_correo_normaliza():
    r = LoginRequest(correo="  Admin@Buydrax.Local  ", contrasena="secreta")
    assert r.correo == "admin@buydrax.local"


def test_usuario_rol_invalido():
    with pytest.raises(ValidationError):
        UsuarioCreate(nombres="A", apellidos="B", correo="a@b.com", contrasena="Password123!", rol="ROL_INEXISTENTE")


def test_usuario_contrasena_corta():
    with pytest.raises(ValidationError):
        UsuarioCreate(nombres="A", apellidos="B", correo="a@b.com", contrasena="123", rol="EMPLEADO")


def test_usuario_valido():
    u = UsuarioCreate(nombres="Ana", apellidos="García", correo="ana@empresa.com", contrasena="Segura123!", rol="SUPERVISOR")
    assert u.rol == "SUPERVISOR"


def test_empresa_nombre_corto():
    with pytest.raises(ValidationError):
        EmpresaCreate(nombre="A", dominio="empresa.com")


def test_contrato_salario_negativo():
    with pytest.raises(ValidationError):
        ContratoCreate(tipo_contrato="OBRA", salario=Decimal("-1"), fecha_inicio=date.today(), arl="SURA")


def test_contrato_salario_cero():
    c = ContratoCreate(tipo_contrato="FIJO", salario=Decimal("0"), fecha_inicio=date.today(), arl="SURA")
    assert c.salario == 0


def test_novedad_dias_negativos():
    with pytest.raises(ValidationError):
        NovedadCreate(tipo_novedad="INCAPACIDAD", fecha_inicio=date.today(), fecha_fin=date.today(), total_dias=-1)


def test_asistencia_campos_obligatorios():
    with pytest.raises(ValidationError):
        AsistenciaCreate(fecha=date.today())  # falta estado y hora


def test_asistencia_valida():
    a = AsistenciaCreate(fecha=date.today(), hora_entrada=time(8, 0), estado_asistencia="PRESENTE")
    assert a.estado_asistencia == "PRESENTE"
