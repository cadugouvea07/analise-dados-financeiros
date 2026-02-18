# Automação de Conciliação Bancária - Real Case Python

Este projeto simula um cenário real de **conciliação bancária** e **análise de dados financeiros** utilizando Python e SQL. O objetivo é demonstrar como automatizar o cruzamento de dados entre um sistema ERP e um extrato bancário, identificando pendências e discrepâncias.

## 📋 Descrição do Projeto

O projeto consiste em três etapas principais:
1.  **Geração de Dados Sintéticos**: Criação de bases de dados fictícias simulando um ERP e um extrato bancário, com introdução proposital de ruídos (atrasos, taxas, divergências de valores) para tornar o cenário realista.
2.  **Tratamento e Conciliação (ETL)**: Leitura dos arquivos CSV, limpeza dos dados, criação de chaves de ligação e cruzamento (merge) das informações.
3.  **Análise e Insights**: Armazenamento dos dados tratados em um banco de dados SQLite e execução de consultas SQL para gerar resumos financeiros.

## 🛠️ Tecnologias Utilizadas

*   **Python**: Linguagem principal.
*   **Pandas**: Manipulação e análise de dados tabulares.
*   **NumPy**: Cálculos numéricos e lógica condicional.
*   **SQLite3**: Banco de dados relacional leve para armazenamento local.
*   **SQL**: Linguagem de consulta para extração de insights.

## 📂 Estrutura dos Arquivos

*   `gerador_dados.py`: Script responsável por criar os arquivos `base_erp.csv` e `extrato_banco.csv` com dados aleatórios e cenários de erro controlados.
*   `analise_exploratoria.py`: Script que carrega os dados brutos, realiza a transformação (conversão de datas, extração de texto), executa a conciliação (cruzamento de dados) e salva o resultado na tabela `conciliacao` do banco de dados `banco_bpo.db`.
*   `insights_sql.py`: Conecta ao banco de dados SQLite e executa queries para totalizar os valores conciliados e pendentes.
*   `base_erp.csv` e `extrato_banco.csv`: Arquivos de entrada gerados pelo script.
*   `banco_bpo.db`: Banco de dados SQLite contendo a tabela final tratada.

## 🚀 Como Executar

Certifique-se de ter o Python e as bibliotecas necessárias instaladas:

```bash
pip install pandas numpy
```

Execute os scripts na seguinte ordem:

1.  **Gerar os dados**:
    ```bash
    python gerador_dados.py
    ```
2.  **Processar e Conciliar**:
    ```bash
    python analise_exploratoria.py
    ```
3.  **Visualizar Resultados**:
    ```bash
    python insights_sql.py
    ```

## 📊 Resultados Esperados

Ao executar o `insights_sql.py`, você verá um resumo no terminal agrupando os registros por status ("Conciliado" ou "Pendente/Divergente"), com a contagem de notas e a soma dos valores esperados.

---
*Este projeto foi desenvolvido como parte de um portfólio de estudos em Engenharia de Dados e Analytics.*
