import csv
import copy

meu_veiculo = {
    "vin" : "<empty>",
    "make" : "<empty>" ,
    "model" : "<empty>" ,
    "year" : 0,
    "range" : 0,
    "topSpeed" : 0,
    "zeroSixty" : 0.0,
    "mileage" : 0
}

for key, value in meu_veiculo.items():
    print("{} : {}".format(key, value))
    
    
inventario = []

with open('car_fleet.csv') as csvFile:
    csvReader = csv.reader(csvFile, delimiter=',')
    contadorLinhas = 0

    for row in csvReader:
        if contadorLinhas == 0:
            print(f'Nomes das colunas: {", ".join(row)}')
            contadorLinhas += 1
        else:
            print(
                f'vin: {row[0]} marca: {row[1]}, modelo: {row[2]}, ano: {row[3]}, '
                f'autonomia: {row[4]}, velocidadeMáxima: {row[5]}, '
                f'zeroASessenta: {row[6]}, quilometragem: {row[7]}'
            )

            veiculoAtual = copy.deepcopy(meu_veiculo)
            veiculoAtual["vin"] = row[0]
            veiculoAtual["make"] = row[1]        # marca
            veiculoAtual["model"] = row[2]       # modelo
            veiculoAtual["year"] = row[3]        # ano
            veiculoAtual["range"] = row[4]       # autonomia
            veiculoAtual["topSpeed"] = row[5]    # velocidade máxima
            veiculoAtual["zeroSixty"] = row[6]   # 0 a 60 mph
            veiculoAtual["mileage"] = row[7]     # quilometragem

            inventario.append(veiculoAtual)
            contadorLinhas += 1

    print(f'Processado {contadorLinhas} linhas.')

for myCarProperties in inventario:
    for key, value in myCarProperties.items():
        print("{} : {}".format(key,value))
        print("-----")