import numpy as np
from wave_sim.boundary_conditions import apply_boundary
from .solver import step
from .config import T, dt, c, BOUNDARY_TYPE


def run_simulation(U0, dx, dy):

    steps = int(T / dt)

    U_prev = U0.copy()
    U_curr = U0.copy()

    history = []

    for _ in range(steps):

        U_next = step(U_prev, U_curr, dx, dy, dt, c)

        # 🔥 ICI on utilise le paramètre global
        U_next = apply_boundary(U_next, boundary_type=BOUNDARY_TYPE)

        U_prev, U_curr = U_curr, U_next

        history.append(U_curr.copy())

    return history

print("BC =", BOUNDARY_TYPE)