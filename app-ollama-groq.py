import streamlit as st
from groq import Groq

# ======================================================
# 🔑 Configuración del cliente
# ======================================================
import os
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    st.error("⚠️ Falta la variable de entorno 'GROQ_API_KEY'. Configúrala en Streamlit Cloud.")
    st.stop()

client = Groq(api_key=GROQ_API_KEY)

# ======================================================
# 🧠 Configuración de la app Streamlit
# ======================================================
st.set_page_config(page_title="Chat IA (Llama 3 - Groq)", page_icon="🤖", layout="centered")
st.title("🤖 Chat IA con Memoria (Groq + Llama 3)")

# ======================================================
# 💾 Estado de la conversación
# ======================================================
if "messages" not in st.session_state:
    st.session_state["messages"] = []  # [{"role": "user"|"assistant", "content": texto}]

# ======================================================
# 💬 Mostrar historial
# ======================================================
for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ======================================================
# 🧩 Entrada del usuario
# ======================================================
if prompt := st.chat_input("Escribe tu mensaje..."):
    st.session_state["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.spinner("Generando respuesta..."):
        try:
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=st.session_state["messages"]
            )
            answer = response.choices[0].message.content
            st.session_state["messages"].append({"role": "assistant", "content": answer})
        except Exception as e:
            answer = f"❌ Error al conectar con Groq API: {e}"
            st.session_state["messages"].append({"role": "assistant", "content": answer})

    with st.chat_message("assistant"):
        st.markdown(answer)

# ======================================================
# 🧹 Botón para limpiar conversación
# ======================================================
if st.sidebar.button("🧹 Limpiar conversación"):
    st.session_state["messages"] = []
    st.experimental_rerun()

