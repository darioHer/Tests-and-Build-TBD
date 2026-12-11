"""Suite de pruebas unitarias e integración (Taller 3: Robustez del CI y Pruebas).

Cubre:
1. Operaciones aritméticas de Calculator (`suma`, `resta`).
2. Comportamiento de Feature Flags con ConfigCat (ON, OFF, sin SDK key, fallo de red).
3. Endpoints HTTP de Flask (`/health`, `/api/suma`, `/api/resta`).
"""

import sys
import types

import pytest

from app import app
from main import RESTA_FLAG, Calculator, FeatureDisabledError, configcat_flag


def flag_on(key, default=False):
    return True


def flag_off(key, default=False):
    return False


# --- Pruebas de lógica de negocio ---

def test_sums_2_numbers():
    """suma() funciona siempre, sin depender de ningún Feature Flag."""
    assert Calculator(flag_provider=flag_off).suma(2, 2) == 4


def test_resta_2_numbers_con_flag_encendido():
    """resta() retorna el resultado esperado cuando `resta_enabled` está en ON."""
    assert Calculator(flag_provider=flag_on).resta(5, 3) == 2


def test_resta_con_flag_apagado_lanza_error():
    """resta() bloquea la ejecución cuando `resta_enabled` está en OFF."""
    with pytest.raises(FeatureDisabledError):
        Calculator(flag_provider=flag_off).resta(5, 3)


def test_resta_consulta_el_flag_correcto():
    """Verifica que Calculator consulta exactamente la clave `resta_enabled`."""
    consultados = []

    def spy(key, default=False):
        consultados.append(key)
        return True

    Calculator(flag_provider=spy).resta(10, 4)
    assert consultados == [RESTA_FLAG]


# --- Pruebas de integración con ConfigCat ---

def test_sin_sdk_key_el_flag_esta_apagado(monkeypatch):
    """Sin CONFIGCAT_SDK_KEY configurada, el flag permanece apagado por seguridad."""
    monkeypatch.delenv("CONFIGCAT_SDK_KEY", raising=False)
    assert configcat_flag(RESTA_FLAG) is False


def test_configcat_encendido(monkeypatch):
    """Simula respuesta ON desde el SDK de ConfigCat."""

    class FakeClient:
        def get_value(self, key, default):
            return True

    monkeypatch.setenv("CONFIGCAT_SDK_KEY", "fake-sdk-key")
    monkeypatch.setitem(
        sys.modules, "configcatclient", types.SimpleNamespace(get=lambda key: FakeClient())
    )
    assert configcat_flag(RESTA_FLAG) is True


def test_si_configcat_falla_el_flag_queda_apagado(monkeypatch):
    """Ante un fallo de red en ConfigCat, se aplica fallback seguro en OFF."""

    def boom(sdk_key):
        raise RuntimeError("Error de red simulado")

    monkeypatch.setenv("CONFIGCAT_SDK_KEY", "fake-sdk-key")
    monkeypatch.setitem(sys.modules, "configcatclient", types.SimpleNamespace(get=boom))
    assert configcat_flag(RESTA_FLAG) is False


# --- Pruebas de endpoints HTTP (Render Health Check + API) ---

def test_health_endpoint():
    """Verifica que /health responda HTTP 200 para el Health Check de Render."""
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"


def test_api_suma_endpoint():
    """Verifica el endpoint /api/suma."""
    client = app.test_client()
    resp = client.get("/api/suma?a=7&b=3")
    assert resp.status_code == 200
    assert resp.get_json()["resultado"] == 10


def test_api_resta_bloqueado_sin_flag(monkeypatch):
    """Verifica que /api/resta retorna HTTP 403 cuando el flag está en OFF."""
    monkeypatch.delenv("CONFIGCAT_SDK_KEY", raising=False)
    client = app.test_client()
    resp = client.get("/api/resta?a=5&b=2")
    assert resp.status_code == 403
    assert resp.get_json()["enabled"] is False
