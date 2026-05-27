import numpy as np

def laplacian(U, dx, dy):

    center = U[1:-1, 1:-1]

    left  = U[1:-1, :-2]
    right = U[1:-1, 2:]
    up    = U[:-2, 1:-1]
    down  = U[2:, 1:-1]

    Uxx = (left + right - 2*center) / dx**2
    Uyy = (up + down - 2*center) / dy**2

    return Uxx + Uyy