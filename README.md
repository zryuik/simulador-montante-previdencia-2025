# 📊 Maricá Investment Extractor – Desafio P2

Geração de Montantes Mensais da Previdência Pública (2025)

Este projeto foi desenvolvido como parte do **Desafio P2**, cujo objetivo é criar um script capaz de **gerar automaticamente um arquivo CSV** contendo o montante mensal investido pela Previdência Pública de Maricá (RJ) no ano de **2025**.

Embora o desafio original envolva consumo de API, esta solução simula os valores mensais aplicando **juros compostos** sobre um valor inicial, gerando dados estruturados e prontos para análise.

---

## 🚀 Objetivo do Projeto

* Gerar automaticamente uma lista de meses entre janeiro e agosto de 2025
* Calcular o montante mensal a partir de um valor inicial e uma taxa fixa
* Exportar os dados em um arquivo **resultado.csv**
* Preparar os dados de maneira organizada para uso posterior em análises e dashboards

---

## 🧠 Como o Script Funciona

O projeto está dividido em três funções principais:

### 📅 1. gerar_meses(inicio, fim)

Cria uma lista de meses no formato **MM/YYYY** dentro de um intervalo.

---

### 📈 2. calcular_montantes(valor_inicial, taxa_mensal, meses)

Aplica **juros compostos** mês a mês sobre o valor inicial, gerando os montantes.

---

### 📄 3. gerar_csv(meses, montantes, arquivo_saida)

Gera o arquivo CSV com duas colunas:

* **mes**
* **montante**

---

## 🏗️ Estrutura do Projeto

```
📂 Marica-Investment-Extractor
│── 📄 main.py
│── 📄 resultado.csv  (gerado automaticamente)
│── 📄 README.md
```

---

## ▶️ Como Executar

1. Certifique-se de ter o **Python 3.x** instalado.
2. Baixe ou clone o repositório.
3. Execute o script:

```sh
python main.py
```

4. Será gerado o arquivo:

```
resultado.csv
```

Com todos os meses e montantes calculados.

---

## 📦 Exemplo de Saída (CSV)

```
mes,montante
01/2025,411200000.00
02/2025,422713600.00
...
08/2025,507901276.23
```

---

## 🧑‍💻 Autor

**Yure Santos**

Curso: Análise e Desenvolvimento de Sistemas
