import numpy as np

from wave_sim.config import L, N, A, dt
from wave_sim.initial_conditions import gaussian
from wave_sim.simulation import run_simulation
from wave_sim.visualization import animate_3d_plotly

# grille
x = np.linspace(0, L, N)
y = np.linspace(0, L, N)
X, Y = np.meshgrid(x, y)

dx = dy = L / (N - 1)

# condition initiale
x0, y0 = L/2, L/2
sigma = 0.1

U0 = gaussian(X, Y, x0, y0)

# simulation
history = run_simulation(U0, dx, dy)

# animation 3D
animate_3d_plotly(history, X, Y, dt)