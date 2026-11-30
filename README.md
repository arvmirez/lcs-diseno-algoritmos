# LCS: recursión directa, Hirschberg y programación dinámica

Tres algoritmos que calculan una subsecuencia común más larga (LCS) de dos cadenas,
y un experimento que compara su tiempo de CPU y su memoria.

| Archivo | Contenido |
|---|---|
| `lcs.py` | Versión A (recursiva directa), B (Hirschberg) y C (programación dinámica tabular) |
| `test_lcs.py` | Pruebas de corrección |
| `experimentos.py` | Ejecuta las pruebas, mide CPU y memoria pico y escribe `resultados.csv` |
| `resultados.csv` | Resultados de la ejecución usada en la memoria |

## Ejecución

Solo hace falta Python 3 (biblioteca estándar, cualquier sistema operativo):

```
python3 experimentos.py
```

Tarda alrededor de dos minutos; casi todo el tiempo se va en la versión A.
Para lanzar solo las pruebas: `python3 -m unittest test_lcs`.
