# Práctica 3 - ADA
Alumno: González Miranda Julio César.

Los CSV contienen valores simulados; no son mediciones reales. Los programas imprimen tiempo de operación (sin generación de datos) y memoria pico RSS de todo el proceso en Linux. Ejecutar cada caso en un proceso independiente. El RSS real no es directamente comparable con la memoria estimada de datos de las tablas.

## Python 3 (Linux)
```sh
python3 practica3.py quick 100000 --bits 32
python3 practica3.py quick 100000 --bits 64 --k 250
python3 practica3.py matrix 128 --layout 2d --algo traditional
python3 practica3.py matrix 128 --layout flat --algo strassen
```

## C++17 (Linux)
```sh
g++ -O2 -std=c++17 practica3.cpp -o practica3
./practica3 quick 100000 32
./practica3 quick 100000 64 250
./practica3 matrix 128 2d traditional
./practica3 matrix 128 flat strassen
```

Tamaños Quickselect: 1000, 5000, 10000, 50000, 100000, 500000, 1000000, 5000000, 10000000. Matrices: 16, 32, 64, 128, 256, 512. Cambiar `2d` por `flat` y `traditional` por `strassen` para cubrir las cuatro combinaciones. Strassen utiliza un umbral de 32. Las semillas son reproducibles dentro de cada lenguaje, no garantizan datos idénticos entre lenguajes.

`generate.py` reproduce las tablas simuladas y el archivo LaTeX. No ejecuta benchmarks.
