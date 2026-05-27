import numpy as np
from .laplacian import laplacian

def step(U_prev, U_curr, dx, dy, dt, c):

    lap = laplacian(U_curr, dx, dy)

    U_next = np.zeros_like(U_curr)

    U_next[1:-1, 1:-1] = (
        2*U_curr[1:-1, 1:-1]
        - U_prev[1:-1, 1:-1]
        + (c**2)*(dt**2)*lap
    )

    return U_next