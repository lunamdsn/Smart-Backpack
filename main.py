import matplotlib.pyplot as plt
from algoritmos import mochila_voraz, mochila_dinamica
import time


def mostrar_resultados(nombre, resultado):
    seleccionados, peso, valor = resultado

    print("\n---", nombre, "---")
    print("Objetos seleccionados:")

    for objeto in seleccionados:
        print(
            objeto["nombre"],
            "- Peso:", objeto["peso"], "kg",
            "- Valor:", objeto["valor"])

    print("Peso total:", peso, "kg")
    print("Valor total:", valor)



def introducir_objetos():
    objetos = []

    cantidad = int(input("¿Cuántos objetos quieres introducir? "))

    for i in range(cantidad):
        print("\nObjeto", i + 1)

        nombre = input("Nombre: ")
        peso = int(input("Peso (kg): "))
        valor = int(input("Valor: "))

        objeto = {
            "nombre": nombre,
            "peso": peso,
            "valor": valor}

        objetos.append(objeto)

    return objetos



def main():
    print("================================")
    print("       SMART BACKPACK")
    print("   Optimizador de mochilas")
    print("================================")

    capacidad = int(input("\nPeso máximo de la mochila (kg): "))

    objetos = introducir_objetos()

    print("\nOBJETOS DISPONIBLES:")
    for objeto in objetos:
        print(
            objeto["nombre"],
            "- Peso:", objeto["peso"], "kg",
            "- Valor:", objeto["valor"])


    inicio = time.perf_counter()
    resultado_voraz = mochila_voraz(objetos, capacidad)
    tiempo_voraz = time.perf_counter() - inicio


    inicio = time.perf_counter()
    resultado_dinamica = mochila_dinamica(objetos, capacidad)
    tiempo_dinamica = time.perf_counter() - inicio


    mostrar_resultados("ALGORITMO VORAZ", resultado_voraz)
    mostrar_resultados("PROGRAMACIÓN DINÁMICA", resultado_dinamica)

    print("\n--- COMPARACIÓN DE TIEMPOS ---")
    print("Tiempo voraz:", tiempo_voraz, "segundos")
    print("Tiempo programación dinámica:", tiempo_dinamica, "segundos")



    algoritmos = ["Voraz", "Programación dinámica"]

    valores = [ resultado_voraz[2], resultado_dinamica[2]]

    plt.figure(figsize=(8, 5))
    plt.bar(algoritmos, valores)
    plt.title("Comparación de valor")
    plt.ylabel("Valor total")
    plt.show()

    pesos = [ resultado_voraz[1], resultado_dinamica[1]]

    plt.figure(figsize=(8, 5))
    plt.bar(algoritmos, pesos)
    plt.title("Comparación de peso")
    plt.ylabel("Peso utilizado (kg)")
    plt.show()


    print("\n================================")
    print("       FIN DEL PROGRAMA")
    print("================================")


if __name__ == "__main__":
    main()