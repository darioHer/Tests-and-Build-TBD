"""Pruebas unitarias para Calculator (Taller 2: verificación local y en CI)."""

from main import Calculator


def test_sums_2_numbers():
    """Verifica que la operación suma() retorne el resultado esperado."""
    assert Calculator().suma(2, 2) == 4


def test_resta_2_numbers():
    """Verifica que la operación resta() retorne el resultado esperado (Issue #2)."""
    assert Calculator().resta(5, 3) == 2
