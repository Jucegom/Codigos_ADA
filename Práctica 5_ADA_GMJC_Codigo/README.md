# Práctica 5 — Análisis y Diseño de algoritmos
Alumno: González Miranda Julio César.

- `algoritmos.py`: doce implementaciones en Python.
- `pruebas.py`: oráculos independientes, pruebas fijas y pseudoaleatorias, benchmark.
- `validacion.csv` y `tiempos.csv`: resultados experimentales originales.
- `graficas.py`: gráficas comparativas (requiere matplotlib).
- `practica.tex`: fuente LaTeX del reporte; los cuatro archivos .py con nombre de problema son extractos para las figuras de código.

## Reproducir
Desde esta carpeta, con Python 3:

```sh
python pruebas.py
python -m pip install matplotlib
python graficas.py
```

Los tiempos varían por equipo. Los valores de la tabla LaTeX corresponden a la corrida original; si se repite el benchmark, deben actualizarse manualmente antes de recompilar con `pdflatex practica.tex`.
