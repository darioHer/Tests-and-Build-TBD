"""Pruebas unitarias iniciales para Calculator."""

from main import Calculator


def test_sums_2_numbers():
    """Verifica que la operación suma() retorne el resultado esperado."""
    assert Calculator().suma(2, 2) == 4
