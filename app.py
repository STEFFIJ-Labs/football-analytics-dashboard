import streamlit as st
from data.roles_coordinates import FORMATIONS, ROLE_COLORS, ROLE_DESCRIPTIONS

# Import the original Matplotlib drawing function
from modules.pitch import draw_formation

# Import the new Plotly interactive drawing function
from modules.pitch_plotly import draw_formation_plotly

# Page configuration
st.set_page_config(
    page_title="Football Analytics Dashboard",
    page_icon="soccer",
    layout="wide",
)

# Main titles
st.title("Football Analytics Dashboard")
st.markdown("**STEFFIJ-Labs** | Tactical Formation Visualizer")

# Sidebar controls
st.sidebar.header("Controls")
selected_formation = st.sidebar.selectbox(
    "Select Formation",
    options=list(FORMATIONS.keys()),
)

st.subheader(f"Formation: {selected_formation}")

# Fetch the data for the selected formation
formation_data = FORMATIONS[selected_formation]

# --- NEW SECTION: TABS FOR STATIC AND INTERACTIVE VIEWS ---

# Create two tabs in the main interface
tab1, tab2 = st.tabs(["Static Board (Matplotlib)", "Interactive Board (Plotly)"])

# First Tab: The original static image
with tab1:
    st.markdown("### Classic Rendering")
    
    # Call the Matplotlib function
    fig_static = draw_formation(selected_formation, formation_data, ROLE_COLORS)
    
    # Display the static plot
    st.pyplot(fig_static)

# Second Tab: The new interactive Plotly map
with tab2:
    st.markdown("### Interactive Rendering")
    
    # Call the Plotly function, passing descriptions for the hover tooltips
    fig_interactive = draw_formation_plotly(selected_formation, formation_data, ROLE_COLORS, ROLE_DESCRIPTIONS)
    
    # Display the interactive Plotly chart
    st.plotly_chart(fig_interactive, use_container_width=True)

# --- END NEW SECTION ---

# Sidebar: Role descriptions dropdowns
st.sidebar.markdown("---")
st.sidebar.markdown("### Roles in this formation:")

for role in formation_data.keys():
    info = ROLE_DESCRIPTIONS.get(role, {})
    full_name = info.get("full_name", role)
    description = info.get("description", "No description available.")
    
    with st.sidebar.expander(f"{role} — {full_name}"):
        st.markdown(description)