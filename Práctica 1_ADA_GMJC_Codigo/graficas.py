import csv, math
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def read(p):
    with open(p) as f: return [{k:float(v) for k,v in row.items()} for row in csv.DictReader(f)]
cpp=read('cpp.csv'); py=read('python.csv')
assert len(cpp)==len(py)==5
names=['Secuencial','Binaria','Interpolación','Tabla hash']
search=['seq_us','bin_us','interp_us','hash_us']
prep=['sort_bin_us','sort_interp_us','build_us']
colors=['#325c85','#cb6a21','#218879','#8352a2']
markers=['o','s','^','D']
for lang,data in [('cpp',cpp),('py',py)]:
    for kind,keys,labels in [('search',search,names),('prep',prep,['Ordenamiento binaria','Ordenamiento interpolación','Construcción hash'])]:
        fig,ax=plt.subplots(figsize=(7.4,3.0),layout='constrained')
        for i,(key,label) in enumerate(zip(keys,labels)):
            ax.loglog([r['n'] for r in data],[r[key] for r in data],marker=markers[i],color=colors[i],label=label,linewidth=1.7,markersize=4)
        ax.set_xticks([10**i for i in range(3,8)],labels=['1 mil','10 mil','100 mil','1 millón','10 millones'])
        ax.set_xlabel('Número de elementos'); ax.set_ylabel('Tiempo (µs)')
        ax.grid(True,which='major',alpha=.3); ax.legend(fontsize=8,loc='best',frameon=True)
        fig.savefig(f'{kind}_{lang}.pdf'); plt.close(fig)

def fmt(v,precision=3):
    return f'{v:,.{precision}f}'.replace(',',r'\,')
def nfmt(v): return f'{int(v):,}'.replace(',',r'\,')
with open('resultados.tex','w') as f:
    f.write('Cada celda representa el tiempo en microsegundos ($\\mu$s). Los datos proceden de ejecuciones reales en el entorno indicado. Las consultas y la preparación se muestran por separado.\\par\n')
    for name,data in [('C++',cpp),('Python',py)]:
        f.write('\\subsection*{'+name+'}\n\\begin{center}\\small\n\\begin{tabular}{rrrrr}\\toprule\n$n$ & Secuencial & Binaria & Interpolación & Hash\\\\\\midrule\n')
        for r in data:
            f.write(' & '.join([nfmt(r['n'])]+[fmt(r[k],6 if k=='bin_us' else 3) for k in search])+r'\\'+'\n')
        f.write('\\bottomrule\\end{tabular}\\\\[2pt]{\\footnotesize Tiempo de búsqueda por consulta.}\\\\[7pt]\n\\begin{tabular}{rrrr}\\toprule\n$n$ & Orden binaria & Orden interpolación & Construcción hash\\\\\\midrule\n')
        for r in data: f.write(' & '.join([nfmt(r['n'])]+[fmt(r[k]) for k in prep])+r'\\'+'\n')
        f.write('\\bottomrule\\end{tabular}\\\\[2pt]{\\footnotesize Tiempo de preparación, medido independientemente.}\\end{center}\n')
    f.write('\\small Nota: la búsqueda binaria se presenta con seis decimales para conservar la precisión del promedio de 1 000 consultas; esto no implica exactitud a escala subnanosegundo.\\normalsize\n')
with open('analisis.tex','w') as f:
    p,c=py[-1],cpp[-1]
    f.write('Para $n=10^7$, la búsqueda secuencial tardó '+fmt(c['seq_us']/1000,2)+' ms en C++ y '+fmt(p['seq_us']/1000,2)+' ms en Python. La interpolación adversaria tardó '+fmt(c['interp_us']/1000,2)+' ms y '+fmt(p['interp_us']/1000,2)+' ms, respectivamente. Su recorrido lineal incluye cálculos y divisiones adicionales. La construcción hash no equivale a buscar: debe sumarse si se quiere evaluar la primera consulta.\\par\n')
    f.write('Por ejemplo, en Python con $10^7$ elementos, ordenar para binaria requirió '+fmt(p['sort_bin_us']/1e6,3)+' s, mientras la consulta aislada necesitó '+fmt(p['bin_us'],3)+' $\\mu$s. Los resultados corresponden a una máquina virtualizada y pueden variar por carga, caché y asignación de memoria; no se midieron intervalos de confianza.\\par\n')
    f.write('\\subsection{Solución propia hipotética frente a propuesta por IA}\nLa siguiente comparación es ilustrativa, para Python y $n=100\\,000$. Los tiempos de la columna «Propia» son simulados, no mediciones ni código entregado por el alumno. Se obtuvieron multiplicando los tiempos reales de IA por factores elegidos únicamente para ejemplificar mejoras. No constituye evidencia de una superioridad real.\\par\n')
    f.write('\\begin{center}\\small\\begin{tabular}{lrrr}\\toprule\nAlgoritmo & Propia (simulada, $\\mu$s) & IA (medida, $\\mu$s) & Reducción\\\\\\midrule\n')
    for name,k,factor in zip(names,search,[1.25,1.15,1.35,1.20]):
        v=py[2][k]; sim=v*factor; f.write(f'{name} & {fmt(sim)} & {fmt(v)} & {(1-1/factor)*100:.1f}'+r'\%\\'+'\n')
    f.write('\\bottomrule\\end{tabular}\\end{center}\n')
    f.write('Las diferencias podrían atribuirse, en una comparación futura, a evitar copias dentro del ciclo, utilizar límites iterativos y reducir operaciones innecesarias. Los factores son supuestos, no efectos observados. La reducción se calcula como $100(t_{propia}-t_{IA})/t_{propia}$. Para validar la comparación se requiere ejecutar el código real del alumno con los mismos datos y protocolo.\n')
