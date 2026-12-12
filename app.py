
import streamlit as st
import pandas as pd
import time

from algoritmos import mochila_voraz, mochila_dinamica


st.set_page_config(
    page_title="Smart Backpack",
    page_icon="🎒",
    layout="wide")


st.title("🎒 Smart Backpack")
st.subheader("Optimizador inteligente de mochilas")

st.write(
    "Introduce los objetos que quieres llevar y descubre "
    "qué combinación consigue el mayor valor.")

st.divider()


cantidad = st.number_input(
    "¿Cuántos objetos quieres introducir?",
    min_value=1,
    max_value=20,
    value=5,
    step=1)


with st.form("formulario_mochila"):

    capacidad = st.number_input(
        "Capacidad máxima de la mochila (kg)",
        min_value=1,
        value=8,
        step=1)

    st.subheader("Objetos disponibles")

    objetos = []

    for i in range(int(cantidad)):

        st.write(f"Objeto {i + 1}")
        col1, col2, col3 = st.columns(3)
        with col1:
            nombre = st.text_input(
                "Nombre",
                key=f"nombre_{i}")

        with col2:
            peso = st.number_input(
                "Peso (kg)",
                min_value=1,
                value=1,
                step=1,
                key=f"peso_{i}")

        with col3:
            valor = st.number_input(
                "Valor",
                min_value=0,
                value=5,
                step=1,
                key=f"valor_{i}")

        objetos.append({
            "nombre": nombre,
            "peso": int(peso),
            "valor": int(valor)})

    calcular = st.form_submit_button(
        "Calcular mejor combinación",
        use_container_width=True)



if calcular:

    if any(objeto["nombre"].strip() == "" for objeto in objetos):
        st.error("Debes introducir un nombre para todos los objetos.")

    else:

        inicio = time.perf_counter()
        resultado_voraz = mochila_voraz(objetos, int(capacidad))
        tiempo_voraz = time.perf_counter() - inicio

        inicio = time.perf_counter()
        resultado_dinamica = mochila_dinamica(objetos, int(capacidad))
        tiempo_dinamica = time.perf_counter() - inicio

        st.divider()
        st.header("📊 Resultados")

        seleccion_voraz, peso_voraz, valor_voraz = resultado_voraz
        seleccion_dinamica, peso_dinamica, valor_dinamica = resultado_dinamica

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Algoritmo voraz")
            st.metric("Valor total", valor_voraz)
            st.metric("Peso utilizado", f"{peso_voraz} kg")

            st.write("Objetos seleccionados:")

            for objeto in seleccion_voraz:
                st.write(
                    f"• {objeto['nombre']} "
                    f"({objeto['peso']} kg)")

        with col2:
            st.subheader("Programación dinámica")
            st.metric("Valor total", valor_dinamica)
            st.metric("Peso utilizado", f"{peso_dinamica} kg")

            st.write("Objetos seleccionados:")

            for objeto in seleccion_dinamica:
                st.write(
                    f"• {objeto['nombre']} "
                    f"({objeto['peso']} kg)")


        st.divider()
        st.subheader("Comparación de valor")

        datos_valor = pd.DataFrame({
            "Algoritmo": ["Voraz", "Programación dinámica"],
            "Valor": [valor_voraz, valor_dinamica]
        }).set_index("Algoritmo")

        st.bar_chart(datos_valor, horizontal=True)


        st.subheader("Comparación de peso")

        datos_peso = pd.DataFrame({
            "Algoritmo": ["Voraz", "Programación dinámica"],
            "Peso (kg)": [peso_voraz, peso_dinamica]
        }).set_index("Algoritmo")

        st.bar_chart(datos_peso, horizontal=True)

        st.subheader("Comparación de tiempos")

        datos_tiempo = pd.DataFrame({
            "Algoritmo": ["Voraz", "Programación dinámica"],
            "Tiempo (microsegundos)": [
                tiempo_voraz * 1_000_000,
                tiempo_dinamica * 1_000_000]
        }).set_index("Algoritmo")

        st.bar_chart(datos_tiempo, horizontal=True)

        st.caption(
            "Los tiempos pueden variar según el ordenador "
            "y el tamaño del problema.")

        st.divider()
        st.subheader("Conclusión")

        diferencia = valor_dinamica - valor_voraz

        if diferencia > 0:
            st.success(
                f"La programación dinámica ha conseguido "
                f"{diferencia} puntos más de valor que "
                "el algoritmo voraz.")

        elif diferencia < 0:
            st.success(
                f"El algoritmo voraz ha conseguido "
                f"{abs(diferencia)} puntos más de valor "
                "que la programación dinámica.")

        else:
            st.success(
                "Ambos algoritmos han encontrado una solución "
                "con el mismo valor.")

        st.write(
            "El algoritmo voraz puede ser más rápido, "
            "pero no siempre encuentra la mejor combinación "
            "de objetos.")

        st.write(
            "La programación dinámica evalúa las posibles "
            "combinaciones y permite encontrar la solución "
            "óptima del problema de la mochila.")