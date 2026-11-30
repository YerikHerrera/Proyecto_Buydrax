"""Pruebas de seguridad fortalecidas (Fase 1)."""

from datetime import timedelta
import pytest
from jose import jwt

from app.nucleo.configuracion import get_settings
from app.nucleo.seguridad import (
    create_access_token, decode_access_token, hash_password, verify_password,
)


def test_hash_and_verify():
    plain = "Secreta123!"
    hashed = hash_password(plain)
    assert hashed != plain
    assert verify_password(plain, hashed) is True
    assert verify_password("otra", hashed) is False


def test_verify_php_style_hash_prefix():
    plain = "test-password"
    hashed_b = hash_password(plain)
    assert hashed_b.startswith("$2b$")
    hashed_y = "$2y$" + hashed_b[4:]
    assert verify_password(plain, hashed_y) is True


def test_verify_password_invalid_and_empty():
    assert verify_password("password", "hash-invalido") is False
    assert verify_password("", hash_password("x")) is False
    assert verify_password("x", "") is False


def test_jwt_roundtrip_with_claims():
    token = create_access_token(subject=42, extra_claims={"rol": "ADMIN_RRHH", "correo": "a@b.com"})
    payload = decode_access_token(token)
    assert payload["sub"] == "42"
    assert payload["rol"] == "ADMIN_RRHH"
    assert payload["correo"] == "a@b.com"
    assert "password" not in payload


def test_decode_invalid_token():
    with pytest.raises(ValueError, match="Token inválido o expirado"):
        decode_access_token("token-no-valido")


def test_decode_expired_token():
    token = create_access_token(subject="u", expires_delta=timedelta(seconds=-10))
    with pytest.raises(ValueError, match="Token inválido o expirado"):
        decode_access_token(token)


def test_decode_wrong_secret():
    settings = get_settings()
    token = jwt.encode({"sub": "u"}, "clave-mala", algorithm=settings.algorithm)
    with pytest.raises(ValueError, match="Token inválido o expirado"):
        decode_access_token(token)


def test_create_token_without_extra_claims():
    token = create_access_token(subject="usuario-prueba")
    payload = decode_access_token(token)
    assert payload["sub"] == "usuario-prueba"
    assert "exp" in payload
    assert "iat" in payload
