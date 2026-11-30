"""Pruebas de las tres versiones. Se ejecutan con: python3 -m unittest test_lcs"""

import itertools
import random
import unittest

from lcs import lcs_hirschberg, lcs_recursiva, lcs_tabular

TODAS = [lcs_recursiva, lcs_hirschberg, lcs_tabular]


def es_subsecuencia(s, t):
    resto = iter(t)
    return all(c in resto for c in s)


def longitud_fuerza_bruta(a, b):
    """Prueba todas las subsecuencias de a, de la más larga a la más corta."""
    for k in range(len(a), -1, -1):
        for indices in itertools.combinations(range(len(a)), k):
            if es_subsecuencia("".join(a[i] for i in indices), b):
                return k


class PruebasLCS(unittest.TestCase):
    def comprobar(self, a, b, longitud, funciones=TODAS):
        # Con empates cada versión puede dar una LCS distinta: se comprueba que
        # sea subsecuencia de ambas cadenas y que tenga la longitud óptima.
        for f in funciones:
            s = f(a, b)
            self.assertTrue(es_subsecuencia(s, a) and es_subsecuencia(s, b), (f.__name__, a, b, s))
            self.assertEqual(len(s), longitud, (f.__name__, a, b, s))

    def test_ejemplo_clasico(self):
        self.comprobar("ABCBDAB", "BDCABA", 4)

    def test_ejemplo_tema3(self):
        # Ejemplo de ADN del tema 3 (LCS de longitud 20). Demasiado largo para A.
        a = "ACCGGTCGAGTGCGCGGAAGCCGGCCGAA"
        b = "GTCGTTCGGAATGCCGTTGCTCTGTAAA"
        self.comprobar(a, b, 20, [lcs_hirschberg, lcs_tabular])

    def test_casos_limite(self):
        self.comprobar("", "", 0)
        self.comprobar("", "ABC", 0)
        self.comprobar("ABC", "", 0)
        self.comprobar("ACAC", "GTGT", 0)        # sin símbolos comunes
        self.comprobar("GATTACA", "GATTACA", 7)  # idénticas
        self.comprobar("aaaa", "aa", 2)

    def test_aleatorias_contra_fuerza_bruta(self):
        rng = random.Random(1)
        for _ in range(300):
            a = "".join(rng.choice("abc") for _ in range(rng.randint(0, 8)))
            b = "".join(rng.choice("abc") for _ in range(rng.randint(0, 8)))
            self.comprobar(a, b, longitud_fuerza_bruta(a, b))

    def test_largas_b_y_c_coinciden(self):
        rng = random.Random(2)
        for n in (100, 300):
            a = "".join(rng.choice("ACGT") for _ in range(n))
            b = "".join(rng.choice("ACGT") for _ in range(n))
            self.comprobar(a, b, len(lcs_tabular(a, b)), [lcs_hirschberg])


if __name__ == "__main__":
    unittest.main()
