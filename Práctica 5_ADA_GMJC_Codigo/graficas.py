import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
rows=list(csv.DictReader(open('tiempos.csv')))
for name in ['Mochila','Cambio','LCSq','LCS']:
    a=[r for r in rows if r['problema']==name]
    fig,ax=plt.subplots(figsize=(7.1,2.65))
    for key,label,mark in [('rec_ms','Recursividad ingenua','o'),('memo_ms','Memoización','s'),('tab_ms','Tabulación','^')]:
        ax.plot([int(r['n']) for r in a],[float(r[key]) for r in a],marker=mark,label=label,linewidth=1.7)
    ax.set_yscale('log'); ax.set_xticks([int(r['n']) for r in a]); ax.set_xlabel({'Mochila':'Número de objetos','Cambio':'Cantidad objetivo','LCSq':'Longitud de cada cadena','LCS':'Longitud de cada cadena'}[name]); ax.set_ylabel('Tiempo (ms, escala log)'); ax.grid(True,which='both',alpha=.2); ax.legend(loc='upper left',fontsize=8); fig.tight_layout(); fig.savefig(name+'.pdf'); plt.close(fig)
