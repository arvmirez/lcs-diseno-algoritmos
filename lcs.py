"""Tres algoritmos para la subsecuencia común más larga (LCS) de dos cadenas.

Las tres funciones reciben dos cadenas y devuelven una LCS. Si hay varias
soluciones óptimas, cada versión puede devolver una distinta.
"""


def lcs_recursiva(a, b):
    """Versión A: recursión directa, sin memoización. Coste exponencial.

    LCS(i, j) = ""                               si i = m o j = n
              = a[i] + LCS(i+1, j+1)             si a[i] = b[j]
              = la más larga de LCS(i+1, j) y LCS(i, j+1)   en otro caso
    """
    m, n = len(a), len(b)

    def rec(i, j):
        if i == m or j == n:
            return ""
        if a[i] == b[j]:
            return a[i] + rec(i + 1, j + 1)
        sin_a = rec(i + 1, j)
        sin_b = rec(i, j + 1)
        return sin_a if len(sin_a) >= len(sin_b) else sin_b

    return rec(0, 0)


def _ultima_fila(a, b):
    """Última fila de la tabla de longitudes: fila[k] = |LCS(a, b[:k])|.

    Solo guarda dos filas a la vez, así que usa O(len(b)) de memoria.
    """
    anterior = [0] * (len(b) + 1)
    for x in a:
        actual = [0]
        for k, y in enumerate(b, 1):
            actual.append(anterior[k - 1] + 1 if x == y else max(actual[k - 1], anterior[k]))
        anterior = actual
    return anterior


def _mejor_corte(a, b):
    """Punto k de b por el que pasa una LCS óptima al partir a por la mitad."""
    mitad = len(a) // 2
    izq = _ultima_fila(a[:mitad], b)
    der = _ultima_fila(a[mitad:][::-1], b[::-1])
    n = len(b)
    return max(range(n + 1), key=lambda k: izq[k] + der[n - k])


def lcs_hirschberg(a, b):
    """Versión B: divide y vencerás de Hirschberg. Tiempo O(mn), espacio O(m+n)."""
    if not a or not b:
        return ""
    if len(a) == 1:
        return a if a in b else ""
    mitad = len(a) // 2
    k = _mejor_corte(a, b)  # las filas se liberan al salir de la función
    return lcs_hirschberg(a[:mitad], b[:k]) + lcs_hirschberg(a[mitad:], b[k:])


def lcs_tabular(a, b):
    """Versión C: programación dinámica tabular. Tiempo y espacio O(mn).

    L[i][j] = |LCS(a[:i], b[:j])|; la tabla completa se guarda para
    reconstruir la solución recorriéndola desde L[m][n].
    """
    m, n = len(a), len(b)
    L = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                L[i][j] = L[i - 1][j - 1] + 1
            else:
                L[i][j] = max(L[i - 1][j], L[i][j - 1])

    resultado = []
    i, j = m, n
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            resultado.append(a[i - 1])
            i, j = i - 1, j - 1
        elif L[i - 1][j] >= L[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return "".join(reversed(resultado))
