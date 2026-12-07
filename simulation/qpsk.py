"""Independent ideal complex-baseband reference, not RFSoC firmware."""
import numpy as np

def modulate(bits):
    bits = np.asarray(bits)
    if bits.ndim != 1 or bits.size % 2 or not np.all(np.isin(bits, [0, 1])):
        raise ValueError('Expected an even-length binary vector')
    b = bits.astype(float).reshape(-1, 2)
    return ((1-2*b[:,0])+1j*(1-2*b[:,1]))/np.sqrt(2)

def demodulate(samples):
    z = np.asarray(samples)
    return np.column_stack((z.real < 0, z.imag < 0)).astype(np.uint8).ravel()

def awgn(samples, ebn0_db, rng):
    # Unit-energy QPSK: Es=1, Eb=1/2, variance per real dimension=N0/2.
    sigma = np.sqrt(1/(4*10**(ebn0_db/10)))
    return samples + sigma*(rng.standard_normal(samples.shape)+1j*rng.standard_normal(samples.shape))
