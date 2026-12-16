import numpy as np
import matplotlib.pyplot as plt


def draw_tile(ax, arms, direction, title, label_text):
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect('equal')
    ax.axis('off')
    angles = np.linspace(np.pi / 2, np.pi / 2 + 2 * np.pi, arms, endpoint=False)
    radius = 1.0
    for theta in angles:
        x_outer = radius * np.cos(theta)
        y_outer = radius * np.sin(theta)
        if direction == 'out':
            start, end = (0, 0), (x_outer, y_outer)
        else:
            start, end = (x_outer, y_outer), (0, 0)
        ax.annotate(
            "",
            xy=end,
            xytext=start,
            arrowprops=dict(
                arrowstyle="-|>",
                color="black",
                lw=1.3,
                mutation_scale=12,
                shrinkA=7,
                shrinkB=7,
            ),
            zorder=1,
        )
        ax.scatter(
            x_outer,
            y_outer,
            s=75,
            color="#33e6ff",
            edgecolor="black",
            linewidth=0.9,
            zorder=3,
        )
    ax.scatter(0, 0, s=110, color="#e61919", edgecolor="black", linewidth=1.0, zorder=4)
    ax.set_title(title, fontsize=9.5, fontweight="bold", pad=4)
    ax.text(0, -1.35, label_text, ha="center", va="center", fontsize=9)
