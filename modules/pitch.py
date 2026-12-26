# File: modules/pitch.py
import matplotlib.pyplot as plt
from mplsoccer import Pitch

def draw_formation(formation_name, formation_data, role_colors):
    """Draws a classic pitch using mplsoccer with proper role overlays and grass stripes."""
    # stripe=True automatically adds professional vertical grass stripes
    pitch = Pitch(pitch_type='statsbomb', pitch_color='#2d5a27', line_color='white', stripe=True)
    fig, ax = pitch.draw(figsize=(8, 5.5))
    
    for role, positions in formation_data.items():
        for (x, y) in positions:
            color = role_colors.get(role, "#ffffff")
            
            # 1. Draw the player marker dot
            pitch.scatter(x, y, ax=ax, s=550, color=color, edgecolors='white', linewidth=2, zorder=3)
            
            # 2. FIX: Passed 'role' as a direct positional argument instead of 'text=role'
            pitch.text(x, y, role, ax=ax, color='white', ha='center', va='center',
                       fontproperties={'weight': 'bold', 'size': 9, 'family': 'sans-serif'}, zorder=4)
            
    ax.set_title(f"Classic Formation: {formation_name}", color='white', fontsize=14, pad=10, weight='bold')
    fig.patch.set_facecolor('#1a1a2e') # Matches the layout theme
    return fig