import numpy as np


def apply_boundary(U, boundary_type):
    """
    Applique les conditions aux limites sur U (2D grid).

    Parameters
    ----------
    U : np.ndarray
        Champ 2D de la solution
    boundary_type : str
        "dirichlet", "neumann", "absorbing"
    damping : float
        facteur d'absorption (pour absorbing)
    """

    if boundary_type == "dirichlet":
        # u = 0 sur les bords
        U[0, :] = 0
        U[-1, :] = 0
        U[:, 0] = 0
        U[:, -1] = 0

    elif boundary_type == "neumann":
        # dérivée normale nulle (copie des valeurs internes)
        U[0, :] = U[1, :]
        U[-1, :] = U[-2, :]
        U[:, 0] = U[:, 1]
        U[:, -1] = U[:, -2]

    else:
        raise ValueError(f"Unknown boundary_type: {boundary_type}")

    return U