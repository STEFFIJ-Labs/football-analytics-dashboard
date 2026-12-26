# File: app.py
import streamlit as st

# Import classic data and rendering engines
from data.roles_coordinates import FORMATIONS, ROLE_COLORS, ROLE_DESCRIPTIONS
from modules.pitch import draw_formation
from modules.pitch_plotly import draw_formation_plotly, draw_dynamic_playbook_plotly

# Import the new Manager Playbook data
from data.manager_tactics import MANAGERS_PLAYBOOK

# Page configuration
st.set_page_config(
    page_title="STEFFIJ-Labs | Tactical Analytics",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- SIDEBAR NAVIGATION ---
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/53/53283.png", width=50)
st.sidebar.title("🔬 Tactical Labs")
st.sidebar.markdown("Advanced Football Analytics Dashboard")
st.sidebar.markdown("---")

# Main menu selector
app_mode = st.sidebar.radio(
    "SELECT MODULE:",
    [
        "1. Classic Formations", 
        "2. Modern Manager Playbook", 
        "3. The Algorithmic Eye"
    ]
)

st.sidebar.markdown("---")

# ==========================================
# MODULE 1: CLASSIC FORMATIONS
# ==========================================
if app_mode == "1. Classic Formations":
    st.title("1. Classic Formations")
    st.markdown("Static tactical boards displaying traditional starting positions.")
    
    selected_formation = st.sidebar.selectbox("Select Formation", options=list(FORMATIONS.keys()))
    st.subheader(f"Formation: {selected_formation}")
    formation_data = FORMATIONS[selected_formation]
    
    tab1, tab2 = st.tabs(["Interactive Board (Plotly)", "Static Board (Matplotlib)"])
    
    with tab1:
        st.markdown("### Interactive Rendering (Hover for details)")
        fig_interactive = draw_formation_plotly(selected_formation, formation_data, ROLE_COLORS, ROLE_DESCRIPTIONS)
        st.plotly_chart(fig_interactive, width='stretch')
        
    with tab2:
        st.markdown("### Classic Rendering")
        fig_static = draw_formation(selected_formation, formation_data, ROLE_COLORS)
        st.pyplot(fig_static)

    st.sidebar.markdown("### Roles in this formation:")
    for role in formation_data.keys():
        info = ROLE_DESCRIPTIONS.get(role, {})
        full_name = info.get("full_name", role)
        with st.sidebar.expander(f"{role} — {full_name}"):
            st.markdown(info.get("description", "No description available."))

# ==========================================
# MODULE 2: MODERN MANAGER PLAYBOOK
# ==========================================
elif app_mode == "2. Modern Manager Playbook":
    st.title("2. Modern Manager Playbook")
    st.markdown("Dynamic tactical setups and functional roles applied by elite coaches.")
    
    # Selector for the manager's tactic
    selected_tactic = st.sidebar.selectbox(
        "Select Manager & Tactical Setup", 
        options=list(MANAGERS_PLAYBOOK.keys())
    )
    
    tactic_data = MANAGERS_PLAYBOOK[selected_tactic]
    
    # Display the tactical concept text above the board
    st.info(f"**Tactical Concept:** {tactic_data['tactical_concept']}")
    
    # Draw the dynamic pitch with animations
    fig_playbook = draw_dynamic_playbook_plotly(selected_tactic, tactic_data)
    st.plotly_chart(fig_playbook, width='stretch')
    
    # Sidebar detailed instructions (FIXED KEY ERROR HERE)
    st.sidebar.markdown("### Tactical Instructions:")
    roles = tactic_data.get("roles", {})
    for role, data in roles.items():
        with st.sidebar.expander(f"{role} — {data['full_name']}"):
            
            # Fetch the new split descriptions safely
            s_desc = data.get("start_description", "No description available.")
            e_desc = data.get("end_description", s_desc)
            
            # Display both phases in the sidebar
            st.markdown(f"**Out of Possession:** {s_desc}")
            st.markdown(f"**In Possession:** {e_desc}")
            
            if data.get('end_pos'):
                st.markdown("🔄 *Includes dynamic movement vector.*")

# ==========================================
# MODULE 3: THE ALGORITHMIC EYE
# ==========================================
elif app_mode == "3. The Algorithmic Eye":
    st.title("3. The Algorithmic Eye")
    st.markdown("How Machine Learning algorithms interpret player roles through raw spatial data.")
    st.info("🚧 Module 3 Construction Zone: Here we will visualize StatsBomb (X, Y) coordinates, clusters, and algorithmic classification probabilities.")

st.sidebar.caption("© 2026 STEFFIJ-Labs")