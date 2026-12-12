def mochila_voraz(objetos, capacidad):
    objetos_ordenados = sorted(
        objetos,
        key=lambda x: x["valor"] / x["peso"],
        reverse=True)

    seleccionados = []
    peso_total = 0
    valor_total = 0

    for objeto in objetos_ordenados:
        if peso_total + objeto["peso"] <= capacidad:
            seleccionados.append(objeto)
            peso_total += objeto["peso"]
            valor_total += objeto["valor"]

    return seleccionados, peso_total, valor_total



def mochila_dinamica(objetos, capacidad):
    n = len(objetos)

    tabla = [[0] * (capacidad + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        peso = objetos[i - 1]["peso"]
        valor = objetos[i - 1]["valor"]

        for w in range(capacidad + 1):
            if peso <= w:
                tabla[i][w] = max(
                    tabla[i - 1][w],
                    valor + tabla[i - 1][w - peso])
            else:
                tabla[i][w] = tabla[i - 1][w]



    seleccionados = []
    w = capacidad

    for i in range(n, 0, -1):
        if tabla[i][w] != tabla[i - 1][w]:
            seleccionados.append(objetos[i - 1])
            w -= objetos[i - 1]["peso"]

    seleccionados.reverse()

    peso_total = sum(objeto["peso"] for objeto in seleccionados)
    valor_total = tabla[n][capacidad]

    return seleccionados, peso_total, valor_total