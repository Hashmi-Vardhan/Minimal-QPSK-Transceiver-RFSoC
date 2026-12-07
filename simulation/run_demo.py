"""Generate deterministic software-only BER and constellation examples."""
from pathlib import Path
import csv
from math import erfc, sqrt
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from qpsk import modulate, demodulate, awgn

def main():
    root=Path(__file__).resolve().parents[1]/'results'
    root.mkdir(exist_ok=True)
    rng=np.random.default_rng(42)
    bits=rng.integers(0,2,200000,dtype=np.uint8)
    tx=modulate(bits)
    assert np.array_equal(bits,demodulate(tx))
    rows=[]
    for db in range(0,11,2):
        rx=awgn(tx,db,rng)
        errors=int(np.count_nonzero(bits != demodulate(rx)))
        rows.append((db,len(bits),errors,errors/len(bits),0.5*erfc(sqrt(10**(db/10)))))
        if db==6:
            fig,ax=plt.subplots(figsize=(6,5));ax.scatter(rx[:3000].real,rx[:3000].imag,s=4,alpha=.25,label='AWGN samples');ax.scatter(tx[:3000].real,tx[:3000].imag,s=12,label='Ideal symbols');ax.set(xlabel='In-phase',ylabel='Quadrature',title='Software reference: QPSK at Eb/N0 = 6 dB');ax.axhline(0,linewidth=.6);ax.axvline(0,linewidth=.6);ax.set_aspect('equal');ax.legend();fig.tight_layout();fig.savefig(root/'software_constellation.png',dpi=150);plt.close(fig)
    with (root/'software_ber.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['eb_n0_db','bits','errors','simulated_ber','theoretical_ber']);w.writerows(rows)
    fig,ax=plt.subplots(figsize=(7,4));a=np.array(rows);nonzero=a[:,3]>0;ax.semilogy(a[nonzero,0],a[nonzero,3],'o-',label='Simulated (nonzero error counts)');ax.semilogy(a[:,0],a[:,4],'--',label='Theoretical');ax.set(xlabel='Eb/N0 (dB)',ylabel='Bit error rate',title='Software reference: coherent QPSK over AWGN');ax.grid(True,which='both',alpha=.3);ax.legend();fig.tight_layout();fig.savefig(root/'software_ber.png',dpi=150);plt.close(fig)
    print(rows)
if __name__=='__main__': main()
