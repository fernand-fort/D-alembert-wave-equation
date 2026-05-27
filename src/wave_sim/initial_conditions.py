import numpy as np
from .config import L, sigma, A

def gaussian(X, Y, x0, y0):
    return A * np.exp(-((X-x0)**2 + (Y-y0)**2) / (2*sigma**2))