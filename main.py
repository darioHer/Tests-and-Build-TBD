"""Módulo principal de la calculadora (Taller 2: Trunk-Based Development).

Incluye las operaciones aritméticas básicas implementadas de forma incremental
en ramas de vida corta (< 24 horas).
"""


class Calculator:
    """Calculadora base con operaciones suma y resta."""

    def suma(self, a: int, b: int) -> int:
        """Retorna la suma de dos números enteros."""
        return a + b

    def resta(self, a: int, b: int) -> int:
        """Retorna la resta de dos números enteros (Issue #2).

        Implementado en rama corta `feature/resta-calculator` bajo TBD.
        """
        return a - b
