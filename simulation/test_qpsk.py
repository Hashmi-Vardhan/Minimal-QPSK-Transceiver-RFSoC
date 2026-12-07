import unittest
import numpy as np
from qpsk import modulate, demodulate, awgn
class TestQPSK(unittest.TestCase):
    def test_all_symbols(self):
        bits=np.array([0,0,0,1,1,0,1,1]);z=modulate(bits)
        self.assertEqual(len(np.unique(z)),4)
        np.testing.assert_array_equal(demodulate(z),bits)
        np.testing.assert_allclose(abs(z),1)
    def test_invalid(self):
        for x in ([0],[0,2]):
            with self.assertRaises(ValueError):modulate(x)
    def test_noise(self):
        z=modulate([0,1]*10000);n=awgn(z,6,np.random.default_rng(7))-z
        self.assertAlmostEqual(np.mean(abs(n)**2),1/(2*10**.6),delta=.008)
if __name__=='__main__': unittest.main()
