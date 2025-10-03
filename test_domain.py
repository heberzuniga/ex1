import unittest
from decimal import Decimal
from domain import convert

class TestConvert(unittest.TestCase):
    def test_basic_round_bankers(self):
        # Caso típico validado numéricamente
        self.assertEqual(convert(100, 6.96), Decimal("685.74"))

    def test_half_to_even_boundary(self):
        # Verifica comportamiento esperado del redondeo bancario
        self.assertEqual(convert(10.50, 6.96), Decimal("71.59"))

    def test_below_minimum(self):
        # Debe lanzar error cuando el neto en destino es < 1.00
        with self.assertRaises(ValueError):
            convert(1.0, 1.05)

    def test_different_rate(self):
        self.assertGreater(convert(100, 7.10), convert(100, 6.90))

if __name__ == "__main__":
    unittest.main()
