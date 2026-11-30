"""Ejecuta las pruebas y mide tiempo de CPU y memoria pico de las tres versiones.

Uso: python3 experimentos.py
Escribe resultados.csv y muestra una tabla por pantalla.
"""

import csv
import random
import statistics
import sys
import time
import tracemalloc
import unittest

from lcs import lcs_hirschberg, lcs_recursiva, lcs_tabular

VERSIONES = {"A": lcs_recursiva, "B": lcs_hirschberg, "C": lcs_tabular}
REPETICIONES = 3

# Serie aleatoria: cadenas uniformes sobre {A, C, G, T}.
# Serie disjunta: a sobre {A, C} y b sobre {G, T}, sin ninguna coincidencia:
# es el peor caso de A (2·C(2n, n) − 1 llamadas).
SERIES = {
    "aleatoria": ([8, 12, 16, 100, 500, 1000, 2000, 4000], "ACGT", "ACGT"),
    "disjunta": ([8, 10, 12, 13, 14], "AC", "GT"),
}
# A es exponencial: solo se ejecuta hasta estos tamaños. Con n = 15 en la serie
# disjunta ya serían 310 millones de llamadas (unos 25 s por ejecución).
MAX_N_A = {"aleatoria": 16, "disjunta": 14}


def generar_pareja(n, alfabeto_a, alfabeto_b):
    rng = random.Random(n)  # semilla fija: siempre las mismas cadenas
    a = "".join(rng.choice(alfabeto_a) for _ in range(n))
    b = "".join(rng.choice(alfabeto_b) for _ in range(n))
    return a, b


def medir_cpu(f, a, b):
    """Segundos de CPU de una llamada. Si dura menos de 0,1 s se repite hasta
    acumular 0,1 s y se divide, porque una sola llamada tan corta es ruidosa."""
    veces, inicio = 0, time.process_time()
    while True:
        f(a, b)
        veces += 1
        transcurrido = time.process_time() - inicio
        if transcurrido >= 0.1:
            return transcurrido / veces


def medir_memoria(f, a, b):
    """Pico de memoria (KiB) reservada por Python durante la llamada."""
    tracemalloc.start()
    f(a, b)
    _, pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return pico / 1024


def main():
    print("Pruebas:")
    pruebas = unittest.defaultTestLoader.loadTestsFromName("test_lcs")
    if not unittest.TextTestRunner(verbosity=1).run(pruebas).wasSuccessful():
        return 1

    filas = []
    for serie, (tamanos, alf_a, alf_b) in SERIES.items():
        for n in tamanos:
            a, b = generar_pareja(n, alf_a, alf_b)
            longitud = len(lcs_tabular(a, b))
            for nombre, f in VERSIONES.items():
                if nombre == "A" and n > MAX_N_A[serie]:
                    continue
                s = f(a, b)
                assert len(s) == longitud, (serie, n, nombre)
                cpu = statistics.median(medir_cpu(f, a, b) for _ in range(REPETICIONES))
                mem = medir_memoria(f, a, b)
                filas.append({"serie": serie, "n": n, "lcs": longitud, "version": nombre,
                              "cpu_s": f"{cpu:.6g}", "memoria_kib": f"{mem:.1f}"})
                print(f"{serie:>9}  n={n:<5} |LCS|={longitud:<5} {nombre}: "
                      f"{cpu:10.6f} s  {mem:12.1f} KiB")

    with open("resultados.csv", "w", newline="") as fichero:
        escritor = csv.DictWriter(fichero, fieldnames=filas[0].keys())
        escritor.writeheader()
        escritor.writerows(filas)
    print(f"Python {sys.version.split()[0]}. Resultados guardados en resultados.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
