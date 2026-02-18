import pandas as pd
import os
import sqlite3

pasta_atual = os.path.dirname(os.path.abspath(__file__))

caminho_erp = os.path.join(pasta_atual, 'base_erp.csv')
caminho_banco = os.path.join(pasta_atual, 'extrato_banco.csv')

df_erp = pd.read_csv(caminho_erp)
df_banco = pd.read_csv(caminho_banco)

#print(df_erp.head())
#print(df_banco.head())

#print(df_erp.info())
#print(df_banco.info())

#print(df_erp.describe())
#print(df_banco.describe())

df_erp['Data_Vencimento'] = pd.to_datetime(df_erp['Data_Vencimento'])
df_banco['Data_Transacao'] = pd.to_datetime(df_banco['Data_Transacao'])

#print(df_erp.head())
#print(df_banco.head())

#print(df_erp.info())
#print(df_banco.info())

df_erp['Chave_cliente'] = df_erp['Cliente'].str.upper().str[:5]
df_banco['Chave_cliente'] = df_banco['Descricao_Banco'].str.extract(r'TED RECEBIDA (.{5})')

#print(df_erp[['Cliente', 'Chave_cliente']].head)

#df_conciliado = pd.merge(df_erp, df_banco, on='Chave_cliente', how='left')

df_conciliado = pd.merge(
    df_erp, 
    df_banco, 
    left_on=['Chave_cliente', 'Valor_Esperado'], 
    right_on=['Chave_cliente', 'Valor_Efetivo'], 
    how='left'
)

#print(df_conciliado[['Cliente', 'Valor_Esperado', 'Valor_Efetivo', 'Descricao_Banco']].head(15))

import numpy as np

df_conciliado['Status_Conciliacao'] = np.where(df_conciliado['Valor_Efetivo'].isna(), 'Pendente/Divergente', 'Conciliado')

print(df_conciliado[['Cliente', 'Valor_Esperado', 'Valor_Efetivo', 'Descricao_Banco', 'Status_Conciliacao']].head(15))

caminho_banco_sql = os.path.join(pasta_atual, 'banco_bpo.db')
conexao = sqlite3.connect(caminho_banco_sql)

df_conciliado.to_sql('conciliacao', conexao, if_exists='replace', index=False)

conexao.close()
