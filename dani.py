import streamlit as st

st.title('Inicio de Sesion')



contraseñas= {
    'Daniel': 1234,
    'Mariana':5678,
    'Jose': 9012,
    'Fredo':9481,
    'Viviana':9481,
    'Geidi': 1342
}
nombre = st.text_input("Ingrese su nombre: ")
contraseña = st.number_input("Ingrese su contraseña: ", step=1, value=0)

if nombre in contraseñas and contraseñas[nombre] == contraseña:
    st.success(f"Bienvenido, {nombre}!")
else:
    st.error('Contraseña incorrecta o usuario no encontrado')

