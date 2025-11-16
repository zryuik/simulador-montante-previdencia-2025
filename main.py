#Nome: Yure Da Conceição Santos
#matricula: 202515201


import csv
from datetime import datetime, timedelta

# Gera a lista de meses entre duas datas
def gerar_meses(inicio, fim):
    meses = []
    data = inicio

    while data <= fim:
        meses.append(data.strftime("%m/%Y"))
        # Avança um mês
        if data.month == 12:
            data = datetime(data.year + 1, 1, 1)
        else:
            data = datetime(data.year, data.month + 1, 1)

    return meses

# Calcula valores mensais aplicando uma taxa sobre o valor inicial
def calcular_montantes(valor_inicial, taxa_mensal, meses):
    resultados = []
    montante = valor_inicial

    for _ in meses:
        montante *= (1 + taxa_mensal)
        resultados.append(montante)

    return resultados

# Gera o arquivo CSV com os meses e montantes
def gerar_csv(meses, montantes, arquivo_saida):
    with open(arquivo_saida, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["mes", "montante"])
        
        for mes, valor in zip(meses, montantes):
            writer.writerow([mes, f"{valor:.2f}"])

# Execução principal
if __name__ == "__main__":
    inicio = datetime(2025, 1, 1)
    fim = datetime(2025, 8, 1)

    meses = gerar_meses(inicio, fim)

    valor_inicial = 400_000_000
    taxa_mensal = 0.028

    montantes = calcular_montantes(valor_inicial, taxa_mensal, meses)

    gerar_csv(meses, montantes, "resultado.csv")

    print("Arquivo resultado.csv gerado.")
