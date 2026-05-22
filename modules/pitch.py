import matplotlib.pyplot as plt
from mplsoccer import Pitch

def draw_formation(formation_name, formation_data, role_colors):
    # 🛠️ Nuova configurazione del campo con strisce e linee tratteggiate
    pitch = Pitch(
        pitch_type="statsbomb",
        pitch_color="#2d5a27",
        stripe=True,
        stripe_color="#234a20",
        line_color="white",
        linewidth=1.5,
        linestyle='--',
        goal_linestyle='-',
         corner_arcs=True
    )
    
    # Crea la figura
    fig, ax = pitch.draw(figsize=(12, 8))
    
    # Disegna i giocatori
    for role, positions in formation_data.items():
        for (x, y) in positions:
            color = role_colors.get(role, "#ffffff")
            ax.scatter(
                x, y,
                s=600,
                color=color,
                edgecolors="white",
                linewidths=1.5,
                zorder=5,
            )
            ax.text(
                x, y,
                role,
                color="white",
                fontsize=7,
                fontweight="bold",
                ha="center",
                va="center",
                zorder=6,
            )
            
    ax.set_title(
        f"Formation: {formation_name}",
        color="white",
        fontsize=14,
        fontweight="bold",
        pad=10,
    )
    fig.patch.set_facecolor("#1a1a2e")
    
    return fig