import sqlite3
import pandas as pd
import os

pasta_atual = os.path.dirname(os.path.abspath(__file__))

caminho_bpo_sql = os.path.join(pasta_atual, 'banco_bpo.db')
conexao = sqlite3.connect(caminho_bpo_sql)

query = """
    SELECT 
        Status_Conciliacao, 
        COUNT(*) as Qtd_Notas, 
        SUM(Valor_Esperado) as Total_R$
    FROM conciliacao
    GROUP BY Status_Conciliacao
"""

df_resumo = pd.read_sql_query(query, conexao)

print(df_resumo)

conexao.close()
