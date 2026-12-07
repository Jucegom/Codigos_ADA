# Práctica 2 — Análisis y Diseño de algoritmos

Implementaciones de Bubble Sort, Merge Sort, Tree Sort, Heap Sort y Counting Sort en C++ y Python. Dataset de reales de precisión fija (centésimas, 0–100), mismo archivo binario para ambos lenguajes; cada tamaño es un prefijo del archivo. Linux x86-64 (double y array('d') de 8 bytes, endian nativo).

```bash
g++ -O3 -std=c++17 sort.cpp -o sort_cpp
./sort_cpp generate 100000000
./sort_cpp Merge 100000
python3 sort.py Merge 100000
python3 bench.py
```

Los nombres de algoritmos aceptados son Bubble, Merge, Tree, Heap y Counting. El generador se puede ejecutar con otro tamaño, incluido 1000000000 (archivo de 8 GB), si se dispone de espacio y memoria suficiente. El script de pruebas omite casos demasiado costosos o que exceden la RAM disponible. Para medir otros casos use los comandos individuales. El tiempo excluye la generación, lectura y verificación; la memoria reportada es VmHWM en KiB, máximo RSS del proceso hasta ese momento, con lectura incluida. Una ejecución por caso, no una media. Los CSV conservan las mediciones y los estados de casos omitidos o interrumpidos. No se incluye el dataset binario por tamaño; se regenera con semilla 42.
