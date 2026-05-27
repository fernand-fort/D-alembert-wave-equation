# 2D Wave Equation Simulation

Numerical simulation of the 2D wave equation using finite differences.

## Overview

This project simulates wave propagation in a 2D domain using an explicit finite-difference scheme.

Implemented features:

- Gaussian initial condition
- Dirichlet and Neumann boundary conditions
- Modular solver architecture
- 3D interactive visualization with Plotly

---

## Mathematical Model

The simulated equation is:

$$
u_{tt} = c^2 \Delta u
$$

with

$$
\Delta u =
\frac{\partial^2 u}{\partial x^2}
+
\frac{\partial^2 u}{\partial y^2}
$$

---

## Numerical Method

Finite-difference discretization:

$$
u_{i,j}^{n+1}
=
2u_{i,j}^n
-
u_{i,j}^{n-1}
+
c^2 dt^2
\Delta_h u_{i,j}^n
$$

where the Laplacian is approximated on a Cartesian grid.

---

## Boundary Conditions

### Dirichlet
Fixed boundary:

$$
u(x=0,y) = u(x,y=L) = u(x=L,y) = u(x,y=0) =0
$$

### Neumann
Zero normal derivative:

$$
\frac{\partial u}{\partial n}=0
$$

---

## Project Structure

```text
src/wave_sim/
├── config.py
├── solver.py
├── simulation.py
├── laplacian.py
├── initial_conditions.py
├── boundary_conditions.py
└── visualization.py
