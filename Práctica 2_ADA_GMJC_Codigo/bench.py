import csv, subprocess, os, sys
from concurrent.futures import ThreadPoolExecutor
sizes=[100000,1000000,10000000,100000000,1000000000]
methods=['Bubble','Merge','Tree','Heap','Counting']
cpus=sorted(os.sched_getaffinity(0))
def run(lang):
    with open(f'{lang}.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['language','algorithm','n','status','seconds','baseline_kib','peak_kib']);f.flush()
        for n in [2000,4000]+sizes:
            for m in (['Bubble'] if n<100000 else methods):
                skip=n==1000000000 or (m=='Bubble' and n>=1000000) or (lang=='Python' and m=='Bubble' and n>=100000) or (lang=='Python' and n>=10000000 and m in ['Merge','Heap']) or (lang=='Python' and n>=100000000 and m=='Tree') or (lang=='C++' and n>=100000000 and m=='Heap')
                if skip:
                    status='RAM' if n==1000000000 else 'NE'; vals=['','','']
                else:
                    cmd=(['./sort_cpp'] if lang=='C++' else [sys.executable,'sort.py'])+[m,str(n)]
                    cmd=['taskset','-c',str(cpus[0 if lang=='C++' else 1])]+cmd
                    try:
                        r=subprocess.run(cmd,capture_output=True,text=True,timeout=20 if n>=10000000 or m=='Bubble' else 12,check=True)
                        vals=r.stdout.strip().split(',');status='OK'
                    except subprocess.TimeoutExpired:status='TO';vals=['','','']
                    except subprocess.CalledProcessError as e:status='ERROR';vals=['','',''];print(e, e.stderr,flush=True)
                w.writerow([lang,m,n,status,*vals]);f.flush();print(lang,m,n,status,vals,flush=True)
with ThreadPoolExecutor(2) as e:list(e.map(run,['C++','Python']))
