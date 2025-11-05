import streamlit as st
from groq import Groq

st.set_page_config(page_title="Clase 22/10", page_icon="🗣️")

def crear_usuario_groq():
    clave_secreta = st.secrets["CLAVE_API"]
    return Groq(api_key=clave_secreta)

def inicializar_estado():
    if "mensajes" not in st.session_state:
        st.session_state.mensajes = []

def configurar_pagina():

    st.sidebar.title("Configuración de la IA")
    MODELOS = ['llama-3.1-8b-instant', 'llama-3.3-70b-versatile']

    elegir_modelo = st.sidebar.selectbox("Elegi un modelo", options = MODELOS, index = 0)

    return elegir_modelo

def configurar_modelo(cliente, modelo, mensaje):
    configuracion_modelo = cliente.chat.completions.create( model=modelo, messages=[{"role": "user", "content": mensaje}], stream=True)
    return configuracion_modelo

def area_chat():
    contenedorDelChat = st.container(height=400,width=600, border= True)
    with contenedorDelChat: mostrar_historial()

def generar_respuestas(chat_completo):
    respuesta_completa = ""
    for frase in chat_completo:
        if frase.choices[0].delta.content:
            respuesta_completa += frase.choices[0].delta.content
            yield frase.choices[0].delta.content
    return respuesta_completa

def mostrar_historial():
    for mensaje in st.session_state.mensajes:
        with st.chat_message(mensaje["role"]) : st.markdown(mensaje["content"])

def actualizar_historial(rol, contenido):
    st.session_state.mensajes.append({"role": rol, "content": contenido})

def main():
    st.title("Mi Chat Bot IA - El papu")
    st.text("Escribi tu prompt en la entrada de abajo y se mostrará en la caja de texto")

    clienteUsuario = crear_usuario_groq()
    inicializar_estado()
    modelo = configurar_pagina()
    area_chat() 
    mensaje = st.chat_input("Escribi tu mensaje:")

    if mensaje:
        actualizar_historial("user", mensaje)
        chat_completo = configurar_modelo(clienteUsuario, modelo, mensaje)
        
        if chat_completo:
                with st.chat_message("assistant"):
                    respuesta_completa = st.write_stream(generar_respuestas(chat_completo))
                    actualizar_historial("assistant", respuesta_completa)
                    st.rerun()

if __name__ == "__main__":
    main()
