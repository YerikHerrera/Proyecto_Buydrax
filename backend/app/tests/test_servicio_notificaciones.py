"""Notificaciones — requiere id_usuario."""
from unittest.mock import MagicMock
from app.servicios.servicio_notificaciones import ServicioNotificaciones

def test_listar():
    svc = ServicioNotificaciones(MagicMock())
    svc.repo = MagicMock()
    svc.repo.listar_notificaciones.return_value = [MagicMock()]
    assert len(svc.listar(id_usuario=1)) == 1
