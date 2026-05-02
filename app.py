import streamlit as st
import time

# Configuración de la página
st.set_page_config(page_title="Para Viki con Amor", page_icon="❤️", layout="centered")

# CSS para darle el toque "hermoso" y profesional
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        border: 2px solid #ff4b4b;
        background-color: transparent;
        color: white;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #ff4b4b;
        color: white;
        transform: scale(1.05);
    }
    .big-font {
        font-size: 30px !important;
        font-weight: bold;
        color: #ff4b4b;
        text-align: center;
    }
    .love-text {
        font-size: 18px;
        line-height: 1.6;
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)

# Encabezado
st.markdown('<p class="big-font">Para la mujer más increíble: Viki ❤️</p>', unsafe_allow_html=True)

# Sección de mensaje principal
with st.container():
    st.write("---")
    st.markdown("""
    <div class="love-text">
    Viki, quería recordarte lo mucho que significas para mí. Eres esa persona que ha marcado 
    un antes y un después en mi vida. Tu presencia es mi calma, pero también mi energía. 
    Quiero que sepas que <b>siempre</b> estaré aquí, sin importar qué necesites o qué pase.
    </div>
    """, unsafe_allow_html=True)
    st.write("---")

# Interactividad: Un botón para "romper el hielo"
if st.button("Haz clic si quieres saber mi promesa"):
    st.balloons()
    st.success("Mi promesa es simple: Cuidarte, apoyarte y estar para ti en cada paso.")

# El toque "picante" 😏
with st.expander("Un mensaje solo para tus ojos... 😏"):
    st.write("Me encanta tu forma de ser, pero hay ciertas cosas de ti que me vuelven loco... 🔥")
    st.write("Eres la combinación perfecta entre ternura y ese fuego que solo yo conozco.")
    st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExNHJqZ3R4Z3R4Z3R4Z3R4Z3R4Z3R4Z3R4Z3R4Z3R4Z3R4JmVwPXYxX2ludGVybmFsX2dpZl9ieV9pZCZjdD1n/l2SpQyAgvO9X7vHBS/giphy.gif")

# Footer dinámico
st.sidebar.title("Nuestra Conexión")
progreso = st.sidebar.slider("¿Cuánto te quiero hoy?", 0, 100, 100)
st.sidebar.write(f"Nivel de amor: {progreso}% (Y subiendo...)")

if st.sidebar.button("¿Necesitas algo ahora?"):
    st.sidebar.info("Enviando señal de auxilio a mi corazón... ¡Voy en camino!")

