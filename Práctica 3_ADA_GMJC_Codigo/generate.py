import csv, math
from pathlib import Path
ns=[1000,5000,10000,50000,100000,500000,1000000,5000000,10000000]
ms=[16,32,64,128,256,512]
def fmt(x): return f'{x:,.0f}'.replace(',','\\,')
def f(x): return f'{x:.4f}'
q=[]; m=[]
for n in ns:
 for lang,base in [('C++',0.000008),('Python',0.00025)]:
  for bits,coef in [(32,1),(64,1.12)]: q.append([lang,n,bits,(n+1)//2,base*n/1000*coef,n*bits/8/2**20])
for lang,base in [('C++',0.000005),('Python',0.00065)]:
 for n in ms:
  for layout in ['2D','1D']:
   for algo in ['Tradicional','Strassen']:
    factor=(1 if layout=='2D' else (0.78 if lang=='C++' else 1.17))
    levels=max(0,int(math.log2(n/32)))
    # model recursive work plus quadrant operations
    t=base*(n/16)**3*factor
    if algo=='Strassen': t=t*(0.875**levels+0.12*sum((7/8)**i*(32/n)*2**i for i in range(levels)))
    bytes_cell=8 if lang=='C++' or layout=='1D' else 36
    slots=3 if algo=='Tradicional' or n<=32 else 3+4.25*sum(0.25**i for i in range(levels))
    mem=(slots*n*n*bytes_cell + (slots*n*(24 if lang=='C++' else 64) if layout=='2D' else 0))/2**20
    m.append([lang,n,layout,algo,t,mem])
for name,head,rows in [('quickselect_simulado.csv',['lenguaje','n','bits','k','tiempo_s_simulado','memoria_datos_MiB_estimada'],q),('matrices_simulado.csv',['lenguaje','n','layout','algoritmo','tiempo_s_simulado','memoria_datos_MiB_estimada'],m)]:
 with open(name,'w',newline='') as out: w=csv.writer(out);w.writerow(head);w.writerows(rows)
tex=r'''\documentclass[11pt,letterpaper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[spanish]{babel}
\usepackage{lmodern,booktabs,geometry,amsmath}
\geometry{margin=2.25cm}
\setlength{\parindent}{0pt}
\setlength{\parskip}{6pt}
\begin{document}
\begin{titlepage}
\centering
{\Large Instituto Politécnico Nacional\par}
\vspace{0.4cm}
{\large Escuela Superior de Cómputo\par}
\vfill
\rule{0.86\textwidth}{0.6pt}\par
\vspace{0.5cm}
{\Huge\bfseries Práctica 3\par}
\vspace{0.35cm}
{\LARGE Quickselect y multiplicación de Strassen\par}
\vspace{0.5cm}
\rule{0.86\textwidth}{0.6pt}\par
\vfill
{\large\textbf{Alumno:} González Miranda Julio César\par}
\vspace{0.4cm}
{\large\textbf{Materia:} Análisis y Diseño de algoritmos\par}
\vfill
{\large Diciembre de 2026\par}
\end{titlepage}
\section{Selección de Hoare (Quickselect)}
Se busca el elemento que ocuparía la posición $k$ del arreglo ordenado, sin ordenar completamente el arreglo. Se selecciona el pivote central y se particiona el intervalo activo con dos índices. Se continúa únicamente en la partición que contiene la posición buscada.

Se implementó en C++ y Python con arreglos de enteros de 32 y 64 bits. Para cada tamaño $n$, se genera una permutación pseudoaleatoria de $1,\ldots,n$, con semilla 2026. Todos los valores pertenecen al intervalo solicitado $[1,10^7]$. Se toma $k=\lfloor(n+1)/2\rfloor$; el resultado esperado es $k$. El código permite cambiarlo.

\textbf{Complejidad:} tiempo esperado $O(n)$ para permutaciones aleatorias, peor caso $O(n^2)$ y espacio auxiliar $O(1)$ con la implementación iterativa.

\subsection*{Resultados simulados}
Los tiempos son ilustrativos, no mediciones experimentales. Se supone crecimiento lineal promedio, con un costo ligeramente mayor para 64 bits. La memoria corresponde al tamaño de los datos ($n\cdot b/8$ bytes), sin incluir el intérprete ni el proceso.
\begin{center}\small
\begin{tabular}{r r r r r r r}
\toprule
&\multicolumn{2}{c}{C++ (s)}&\multicolumn{2}{c}{Python (s)}&\multicolumn{2}{c}{Memoria (MiB)}\\
$n$&32 bits&64 bits&32 bits&64 bits&32 bits&64 bits\\\midrule
'''
for n in ns:
 rows=[r for r in q if r[1]==n];tex+=' & '.join([f'${fmt(n)}$']+[f'{r[4]:.6f}' for r in rows]+[f(rows[0][5]),f(rows[1][5])])+r' \\'+'\n'
tex+=r'''\bottomrule\end{tabular}\end{center}

\textit{Observación.} En el modelo, 64 bits duplica la memoria del arreglo; el tiempo depende además de caché, compilador y distribución de los pivotes. El algoritmo no necesita una copia adicional de los datos.
\newpage
\section{Multiplicación de matrices}
Se comparan matrices cuadradas de enteros de 16, 32, 64, 128, 256 y 512 filas y columnas, con entradas pseudoaleatorias entre $-9$ y $9$. El método tradicional calcula cada entrada mediante
\[C_{ij}=\sum_{k=0}^{n-1} A_{ik} B_{kj}.\]
Strassen divide las matrices en cuatro bloques y calcula siete productos recursivos en vez de ocho. La implementación usa el método tradicional para bloques de tamaño 32 o menor.
\[
\begin{aligned}
M_1&=(A_{11}+A_{22})(B_{11}+B_{22}), & M_2&=(A_{21}+A_{22})B_{11},\\
M_3&=A_{11}(B_{12}-B_{22}), & M_4&=A_{22}(B_{21}-B_{11}),\\
M_5&=(A_{11}+A_{12})B_{22}, & M_6&=(A_{21}-A_{11})(B_{11}+B_{12}),\\
M_7&=(A_{12}-A_{22})(B_{21}+B_{22}).
\end{aligned}
\]
\[
C=\begin{pmatrix}M_1+M_4-M_5+M_7&M_3+M_5\\M_2+M_4&M_1-M_2+M_3+M_6\end{pmatrix}.
\]
La multiplicación tradicional tiene tiempo $O(n^3)$ y Strassen $O(n^{\log_2 7})\approx O(n^{2.807})$. Ambos requieren $O(n^2)$ espacio total en estas implementaciones, aunque Strassen reserva más matrices temporales.

\textbf{Representación:} 2D utiliza filas separadas (listas de listas o vectores de vectores); 1D usa un arreglo contiguo y el índice $i\cdot n+j$. C++ usa enteros de 64 bits en ambos casos y Python usa \texttt{array('q')} en 1D y enteros de Python en 2D.

\subsection*{Resultados simulados: C++}
'''
def matrix_tables(lang):
 out=''
 for metric,idx,unit in [('Tiempo',4,'s'),('Memoria de datos estimada',5,'MiB')]:
  out+=r'\begin{center}\small '+metric+' ('+unit+r')\par\begin{tabular}{r r r r r}\toprule &\multicolumn{2}{c}{Tradicional}&\multicolumn{2}{c}{Strassen}\\ $n$&2D&1D&2D&1D\\\midrule'+'\n'
  for n in ms:
   vals=[next(r[idx] for r in m if r[:4]==[lang,n,layout,algo]) for algo in ['Tradicional','Strassen'] for layout in ['2D','1D']]
   out+=' & '.join([str(n)]+[f'{v:.6f}' if idx==4 else f'{v:.4f}' for v in vals])+r' \\'+'\n'
  out+=r'\bottomrule\end{tabular}\end{center}'+'\n'
 return out
tex+=matrix_tables('C++')
tex+=r'''\newpage
\subsection*{Resultados simulados: Python}
'''+matrix_tables('Python')+r'''
\section{Discusión y conclusiones}
Las cifras se generaron con un modelo ilustrativo de costos: Quickselect lineal, multiplicación tradicional cúbica y Strassen con siete subproblemas por nivel, agregando sobrecosto de división y suma. Para las matrices se estimó el almacenamiento de entradas, salida, temporales y filas, sin contabilizar todo el proceso. Para Python 2D se supusieron 36 bytes por celda (aproximación a referencia más entero), por lo que el consumo real puede variar por reutilización de objetos.

En C++ el almacenamiento contiguo puede mejorar la localidad de memoria; en Python el acceso a arreglos tipados no necesariamente es más rápido que a listas. Strassen reduce multiplicaciones, pero incorpora operaciones y asignaciones adicionales. Los tiempos de ambas versiones coinciden en el modelo para $n\leq32$ por el umbral elegido.

\textbf{Alcance:} se verificó el funcionamiento con pruebas pequeñas, pero no se ejecutó la batería completa. Todas las tablas son simuladas o estimadas. No hubo un agotamiento de recursos observado; por lo tanto, no se adjuntan capturas de errores. Los programas adjuntos permiten medir tiempos reales y el pico RSS del proceso en Linux para cada caso.

\textbf{Archivos:} \texttt{practica3.py}, \texttt{practica3.cpp}, dos CSV de resultados simulados y un README con instrucciones de ejecución.

\textbf{Referencia:} Cormen, T. H., Leiserson, C. E., Rivest, R. L. y Stein, C. (2022). \textit{Introduction to Algorithms}, 4.a ed., MIT Press.
\end{document}
'''
Path('practica.tex').write_text(tex)
