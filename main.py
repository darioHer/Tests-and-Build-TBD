"""Módulo principal de la calculadora con Feature Flags de ConfigCat (Taller 3).

Desacopla el despliegue técnico (Deployment) de la liberación al usuario (Release)
evaluando el flag `resta_enabled` desde ConfigCat mediante la variable de entorno
`CONFIGCAT_SDK_KEY`, con fallback seguro en `False`.
"""

import os

RESTA_FLAG = "resta_enabled"


class FeatureDisabledError(Exception):
    """Error lanzado cuando se intenta usar una función con su Feature Flag apagado."""


def configcat_flag(key: str, default: bool = False) -> bool:
    """Consulta el estado de un Feature Flag en ConfigCat.

    Si `CONFIGCAT_SDK_KEY` no está definida o si el servicio falla, retorna `default`
    (False), garantizando que ninguna funcionalidad incompleta quede expuesta por error.
    """
    sdk_key = os.environ.get("CONFIGCAT_SDK_KEY")
    if not sdk_key:
        return default
    try:
        import configcatclient

        client = configcatclient.get(sdk_key)
        return bool(client.get_value(key, default))
    except Exception:
        return default


class Calculator:
    """Calculadora con operaciones protegidas por Feature Flags."""

    def __init__(self, flag_provider=configcat_flag):
        # Proveedor inyectable para pruebas unitarias determinísticas sin red
        self._flag = flag_provider

    def suma(self, a: int, b: int) -> int:
        """Retorna la suma de dos enteros (siempre habilitada)."""
        return a + b

    def resta(self, a: int, b: int) -> int:
        """Retorna la resta de dos enteros si el flag `resta_enabled` está activo."""
        if not self._flag(RESTA_FLAG, False):
            raise FeatureDisabledError(
                f"La operación resta está desactivada (flag '{RESTA_FLAG}' = OFF)."
            )
        return a - b
