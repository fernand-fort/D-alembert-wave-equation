import numpy as np
import plotly.io as pio
import plotly.graph_objects as go

pio.renderers.default = "browser"


def animate_3d_plotly(history, X, Y, dt):

    # 🔥 réduire le nombre de frames (CRUCIAL pour perf)
    step = max(1, len(history) // 150)
    history = history[::step]

    vmax = np.max(np.abs(history[0]))

    # -------------------------
    # Frames
    # -------------------------
    frames = []

    for i, Z in enumerate(history):

        frames.append(
            go.Frame(
                data=[
                    go.Surface(
                        z=Z,
                        x=X,
                        y=Y,
                        colorscale="Viridis",
                        cmin=-vmax,
                        cmax=vmax
                    )
                ],
                name=str(i)
            )
        )

    # -------------------------
    # Figure initiale
    # -------------------------
    fig = go.Figure(
        data=[
            go.Surface(
                z=history[0],
                x=X,
                y=Y,
                colorscale="RdBu",
                cmin=-vmax,
                cmax=vmax
            )
        ],
        frames=frames
    )

    # -------------------------
    # Layout stable
    # -------------------------
    fig.update_layout(
        title="2D Wave Equation - 3D Simulation",
        width=800,
        height=700,

        autosize=False,

        scene=dict(
            xaxis=dict(
                title="X",
                range=[X.min(), X.max()]
            ),
            yaxis=dict(
                title="Y",
                range=[Y.min(), Y.max()]
            ),
            zaxis=dict(
                title="Amplitude",
                range=[-vmax, vmax]
            ),

            aspectmode="cube",  # 🔥 FIX PRINCIPAL (stabilité visuelle)

            camera=dict(
                eye=dict(x=1.6, y=1.6, z=1.0)
            )
        ),

        uirevision="locked",  # 🔥 empêche reset de la vue
	dragmode="turntable",
        updatemenus=[
            {
                "type": "buttons",
                "buttons": [
                    {
                        "label": "Play",
                        "method": "animate",
                        "args": [
                            None,
                            {
                                "frame": {"duration": 30, "redraw": True},
                                "fromcurrent": True
                            }
                        ]
                    },
                    {
                        "label": "Pause",
                        "method": "animate",
                        "args": [
                            [None],
                            {
                                "frame": {"duration": 0, "redraw": False}
                            }
                        ]
                    }
                ]
            }
        ]
    )

    fig.show()