from pathlib import Path
import numpy as np
TAMANOS = (1000, 10000, 100000, 1000000, 10000000)
rng = np.random.default_rng(20261210)
Path('datos').mkdir(exist_ok=True)
for n in TAMANOS:
    rng.integers(0, 10**9, size=n, dtype=np.int64).astype('<i8').tofile(f'datos/{n}.bin')
