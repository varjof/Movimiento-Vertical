import streamlit as st
import time
import matplotlib.pyplot as plt

st.set_page_config(layout="wide")
st.title("Simulación de Movimiento Vertical")

# Sidebar for inputs
with st.sidebar:
    st.header("Parámetros de la simulación")
    g = st.slider("Gravedad (g) [m/s²]", min_value=0.1, max_value=20.0, value=9.8, step=0.1)
    vo = st.slider("Velocidad inicial (vo) [m/s]", min_value=-50.0, max_value=50.0, value=0.0, step=0.1)
    ho = st.slider("Altura inicial (ho) [m]", min_value=0.1, max_value=100.0, value=25.0, step=0.1)
    dt = st.slider("Paso de tiempo (dt) [s]", min_value=0.001, max_value=0.1, value=0.01, step=0.001, format="%.3f")
    animation_speed = st.slider("Velocidad de Animación", min_value=0.1, max_value=2.0, value=1.0, step=0.1, help="Controla la velocidad visual de la animación. Un valor más alto significa una animación más rápida.")

# Main content area
st.write("Configura los parámetros en la barra lateral y haz click en 'Iniciar Simulación'.")

if st.button("Iniciar Simulación"): # Button to start simulation
    t = 0.0
    y = ho

    # Calculate max height for plot limits, considering initial velocity
    max_plot_height = ho
    if vo > 0:
        max_plot_height = ho + (vo**2) / (2 * g)
    max_plot_height += 5 # Add some padding above max height

    # Placeholders for dynamic content
    time_display = st.empty()
    animation_plot_area = st.empty()

    # Setup Matplotlib figure and axis
    fig, ax = plt.subplots(figsize=(6, 8))
    ax.set_xlim(-1, 1)
    ax.set_ylim(0, max_plot_height)
    ax.set_xlabel("Posición X (Referencia)")
    ax.set_ylabel("Altura (y) [m]")
    ax.set_title("Animación de la Pelota")
    
    # Initialize ball position as a circle
    ball_circle = plt.Circle((0, y), 0.2, color='blue', label="Pelota")
    ax.add_patch(ball_circle)
    ground_line = ax.axhline(0, color='brown', linestyle='--', linewidth=2, label="Suelo")
    ax.legend()
    ax.set_aspect('auto')
    
    # Simulation loop
    run_simulation = True
    while run_simulation:
        y = -0.5 * g * t**2 + vo * t + ho

        time_display.write(f"Tiempo (t): **{t:.2f}** s")

        ball_circle.set_cy(max(0, y))
        ax.set_title(f"Animación de la Pelota (y = {y:.2f} m)")

        with animation_plot_area:
            st.pyplot(fig)

        if y < 0:
            run_simulation = False
            break

        t += dt
        time.sleep(dt / animation_speed)

    st.success(f"La pelota ha tocado el suelo en **t={t:.2f}** s con **y={y:.2f}** m")
    plt.close(fig) # Close the figure to free up memory after simulation
