# File: modules/pitch_plotly.py
import plotly.graph_objects as go

def draw_formation_plotly(formation_name, formation_data, role_colors, role_descriptions):
    """
    Draws an interactive football pitch and player formation using Plotly.
    Includes mathematical shapes to draw the pitch lines (StatsBomb dimensions).
    """
    # Initialize an empty Plotly figure
    fig = go.Figure()

    # Setup the basic pitch background and draw the white lines
    fig.update_layout(
        plot_bgcolor='#2d5a27',  # Pitch green color
        paper_bgcolor='#1a1a2e', # Dashboard background color
        xaxis=dict(range=[-5, 125], showgrid=False, zeroline=False, visible=False),
        yaxis=dict(range=[-5, 85], showgrid=False, zeroline=False, visible=False),
        width=800,
        height=550,
        title=dict(
            text=f"Formation: {formation_name}", 
            font=dict(color="white", size=18)
        ),
        margin=dict(l=20, r=20, t=50, b=20),
        
        # --- DRAWING THE PITCH LINES ---
        shapes=[
            # Outer pitch boundary (120x80)
            dict(type="rect", x0=0, y0=0, x1=120, y1=80, line=dict(color="white", width=2)),
            
            # Half-way line
            dict(type="line", x0=60, y0=0, x1=60, y1=80, line=dict(color="white", width=2)),
            
            # Center circle (radius 10)
            dict(type="circle", x0=50, y0=30, x1=70, y1=50, line=dict(color="white", width=2)),
            
            # Center spot
            dict(type="circle", x0=59.5, y0=39.5, x1=60.5, y1=40.5, fillcolor="white", line_color="white"),
            
            # Left penalty area
            dict(type="rect", x0=0, y0=18, x1=18, y1=62, line=dict(color="white", width=2)),
            
            # Right penalty area
            dict(type="rect", x0=102, y0=18, x1=120, y1=62, line=dict(color="white", width=2)),
            
            # Left goal area
            dict(type="rect", x0=0, y0=30, x1=6, y1=50, line=dict(color="white", width=2)),
            
            # Right goal area
            dict(type="rect", x0=114, y0=30, x1=120, y1=50, line=dict(color="white", width=2))
        ]
    )

    # Loop through the formation data to plot each player
    for role, positions in formation_data.items():
        for (x, y) in positions:
            # Extract player properties
            color = role_colors.get(role, "#ffffff")
            info = role_descriptions.get(role, {})
            full_name = info.get("full_name", role)
            description = info.get("description", "No description available.")

            # Format the tooltip text using HTML tags for bolding and line breaks
            hover_text = f"<b>{full_name} ({role})</b><br>{description}"

            # Add the player as a scatter point with hover text
            fig.add_trace(go.Scatter(
                x=[x], 
                y=[y],
                mode='markers+text',
                marker=dict(
                    size=28, 
                    color=color, 
                    line=dict(width=2, color='white')
                ),
                text=[role], # Text displayed inside the marker
                textposition="middle center",
                textfont=dict(color='white', size=10, family="Arial Black"),
                hoverinfo="text",
                hovertext=[hover_text], # Text displayed on mouse hover
                showlegend=False
            ))

    return fig