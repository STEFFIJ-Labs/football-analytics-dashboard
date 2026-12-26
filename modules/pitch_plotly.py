# File: modules/pitch_plotly.py
import plotly.graph_objects as go

def _get_base_pitch_layout(title_text):
    """Generates a professional StatsBomb pitch with alternating grass stripes and corner arcs."""
    shapes = []
    
    # 1. Draw 15 alternating professional grass stripes
    for i in range(15):
        x0 = i * 8
        x1 = (i + 1) * 8
        color = '#234f20' if i % 2 == 0 else '#2d5a27'
        shapes.append(
            dict(type="rect", x0=x0, y0=0, x1=x1, y1=80, fillcolor=color, line=dict(width=0), layer="below")
        )
        
    # 2. Standard pitch lines and markings
    shapes.extend([
        dict(type="rect", x0=0, y0=0, x1=120, y1=80, line=dict(color="white", width=2)), # Outer pitch
        dict(type="line", x0=60, y0=0, x1=60, y1=80, line=dict(color="white", width=2)), # Half-way line
        dict(type="circle", x0=50, y0=30, x1=70, y1=50, line=dict(color="white", width=2)), # Center circle
        dict(type="circle", x0=59.5, y0=39.5, x1=60.5, y1=40.5, fillcolor="white", line_color="white"), # Center spot
        dict(type="rect", x0=0, y0=18, x1=18, y1=62, line=dict(color="white", width=2)), # Left penalty area
        dict(type="rect", x0=102, y0=18, x1=120, y1=62, line=dict(color="white", width=2)), # Right penalty area
        dict(type="rect", x0=0, y0=30, x1=6, y1=50, line=dict(color="white", width=2)), # Left goal area
        dict(type="rect", x0=114, y0=30, x1=120, y1=50, line=dict(color="white", width=2)), # Right goal area
        
        # Corner arcs (Quarter circles inside the pitch bounds)
        dict(type="circle", x0=-1, y0=-1, x1=1, y1=1, line=dict(color="white", width=1.5)),
        dict(type="circle", x0=-1, y0=79, x1=1, y1=81, line=dict(color="white", width=1.5)),
        dict(type="circle", x0=119, y0=-1, x1=121, y1=1, line=dict(color="white", width=1.5)),
        dict(type="circle", x0=119, y0=79, x1=121, y1=81, line=dict(color="white", width=1.5)),
    ])

    return dict(
        plot_bgcolor='#2d5a27',
        paper_bgcolor='#1a1a2e',
        xaxis=dict(range=[-5, 125], showgrid=False, zeroline=False, visible=False),
        # FIX: range changed to [85, -5] to invert the Y-axis (Left Flank on TOP, Right Flank on BOTTOM)
        yaxis=dict(range=[85, -5], showgrid=False, zeroline=False, visible=False),
        width=800,
        height=550,
        title=dict(text=title_text, font=dict(color="white", size=18)),
        margin=dict(l=20, r=20, t=60, b=20),
        shapes=shapes
    )

def draw_formation_plotly(formation_name, formation_data, role_colors, role_descriptions):
    """Draws a classic static formation (Module 1)."""
    fig = go.Figure()
    fig.update_layout(**_get_base_pitch_layout(f"Formation: {formation_name}"))

    for role, positions in formation_data.items():
        for (x, y) in positions:
            color = role_colors.get(role, "#ffffff")
            info = role_descriptions.get(role, {})
            hover_text = f"<b>{info.get('full_name', role)} ({role})</b><br>{info.get('description', '')}"

            fig.add_trace(go.Scatter(
                x=[x], y=[y], mode='markers+text',
                marker=dict(size=28, color=color, line=dict(width=2, color='white')),
                text=[role], textposition="middle center",
                textfont=dict(color='white', size=10, family="Arial Black"),
                hoverinfo="text", hovertext=[hover_text], showlegend=False
            ))
    return fig

def draw_dynamic_playbook_plotly(tactic_name, tactic_data):
    """Draws an ANIMATED manager tactic with corrected axis orientation (Module 2)."""
    roles = tactic_data.get("roles", {})
    
    start_x, start_y = [], []
    end_x, end_y = [], []
    texts = []
    
    base_hover_texts = []
    phase1_hover_texts = []
    phase2_hover_texts = []
    
    annotations = []

    for role, data in roles.items():
        sx, sy = data["start_pos"]
        start_x.append(sx)
        start_y.append(sy)
        
        if data.get("end_pos"):
            ex, ey = data["end_pos"]
            end_x.append(ex)
            end_y.append(ey)
            
            annotations.append(dict(
                x=ex, y=ey, ax=sx, ay=sy,
                xref="x", yref="y", axref="x", ayref="y",
                showarrow=True, arrowhead=3, arrowsize=1.2, 
                arrowwidth=2, arrowcolor="rgba(255, 215, 0, 0.4)", 
                opacity=0.7
            ))
        else:
            end_x.append(sx)
            end_y.append(sy)

        full_name = data.get("full_name", role)
        texts.append(role)
        
        s_desc = data.get("start_description", "No description available.")
        e_desc = data.get("end_description", s_desc) 
        
        base_hover_texts.append(f"<b>{full_name} ({role})</b>")
        phase1_hover_texts.append(f"<b>{full_name} ({role})</b><br><i>Phase 1: Out of Possession</i><br>{s_desc}")
        phase2_hover_texts.append(f"<b>{full_name} ({role})</b><br><i>Phase 2: In Possession</i><br>{e_desc}")

    fig = go.Figure(
        data=[go.Scatter(
            x=start_x, y=start_y, mode='markers+text',
            marker=dict(size=28, color="#ff4b4b", line=dict(width=2, color='white')),
            text=texts, textposition="middle center",
            textfont=dict(color='white', size=10, family="Arial Black"),
            hoverinfo="text", hovertext=base_hover_texts, showlegend=False
        )]
    )

    layout = _get_base_pitch_layout(f"Playbook: {tactic_name}")
    layout["annotations"] = annotations
    
    slow_animation_duration = 3000

    layout["updatemenus"] = [dict(
        type="buttons",
        showactive=False,
        direction="left",
        y=1.05, x=1.0, xanchor="right", yanchor="bottom", 
        buttons=[
            dict(
                label="1️⃣ TACTIC P1",
                method="animate",
                args=[["Phase1_Frame"], dict(frame=dict(duration=500, redraw=True), transition=dict(duration=500))]
            ),
            dict(
                label="2️⃣ PLAY P2",
                method="animate",
                args=[["Phase2_Frame"], dict(frame=dict(duration=slow_animation_duration, redraw=True), transition=dict(duration=slow_animation_duration, easing="cubic-in-out"))]
            ),
            dict(
                label="⏮ RESET",
                method="animate",
                args=[["Base_Frame"], dict(frame=dict(duration=500, redraw=True), transition=dict(duration=500))]
            )
        ]
    )]
    fig.update_layout(**layout)

    fig.frames = [
        go.Frame(name="Base_Frame", data=[go.Scatter(x=start_x, y=start_y, hovertext=base_hover_texts)]),
        go.Frame(name="Phase1_Frame", data=[go.Scatter(x=start_x, y=start_y, hovertext=phase1_hover_texts)]),
        go.Frame(name="Phase2_Frame", data=[go.Scatter(x=end_x, y=end_y, hovertext=phase2_hover_texts)])
    ]

    return fig