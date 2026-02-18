import os
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# 1. Configurações Iniciais
np.random.seed(42) # Garante que os dados gerados sejam sempre os mesmos
random.seed(42)

qtd_registros = 50
empresas = ['Tech Solutions LTDA', 'Padaria do João', 'Consultoria Alpha', 'Mercado Central', 'Transportes Veloz']
categorias = ['Licenciamento', 'Venda de Produto', 'Mensalidade', 'Serviços', 'Frete']

# 2. Gerando a Base "Perfeita" (A Verdade)
dados_base = []
data_inicial = datetime(2026, 2, 1)

for i in range(1, qtd_registros + 1):
    data_vencimento = data_inicial + timedelta(days=random.randint(0, 28))
    cliente = random.choice(empresas)
    valor = round(random.uniform(500.0, 5000.0), 2)
    categoria = random.choice(categorias)
    dados_base.append([f'NF-{1000+i}', data_vencimento, cliente, valor, categoria])

df_base = pd.DataFrame(dados_base, columns=['ID_ERP', 'Data_Vencimento', 'Cliente', 'Valor_Esperado', 'Categoria'])

# 3. Criando a Base ERP (Controle Interno)
df_erp = df_base.copy()
df_erp['Status_ERP'] = np.where(np.random.rand(qtd_registros) > 0.2, 'Pago', 'Pendente')

# 4. Criando o Extrato Bancário (Com problemas propositais)
dados_banco = []

for index, row in df_erp.iterrows():
    # Só vai pro banco se o cliente realmente pagou (simulando que alguns "Pagos" no ERP podem ser erro humano)
    if row['Status_ERP'] == 'Pago' and random.random() > 0.05: 
        
        # Problema 1: Atraso no pagamento (Data diferente do ERP)
        dias_atraso = random.choice([0, 0, 0, 1, 3, 5]) 
        data_pagamento = row['Data_Vencimento'] + timedelta(days=dias_atraso)
        
        # Problema 2: Desconto de taxa de boleto/cartão (Valor diferente do ERP)
        desconto = random.choice([0, 0, 4.50, 8.90]) 
        valor_recebido = round(row['Valor_Esperado'] - desconto, 2)
        
        # Problema 3: Nome sujo no extrato
        descricao_banco = f"TED RECEBIDA {row['Cliente'].upper()[:5]}... DOC {random.randint(100,999)}"
        
        dados_banco.append([data_pagamento.strftime('%Y-%m-%d'), descricao_banco, valor_recebido, 'Entrada'])

# Adicionando Problema 4: Taxas surpresas no banco (Não existem no ERP)
datas_taxas = [data_inicial + timedelta(days=d) for d in [5, 15, 25]]
for dt in datas_taxas:
    dados_banco.append([dt.strftime('%Y-%m-%d'), 'TARIFA MANUTENCAO CONTA', -89.90, 'Saida'])
    dados_banco.append([dt.strftime('%Y-%m-%d'), 'IOF', -12.50, 'Saida'])

df_banco = pd.DataFrame(dados_banco, columns=['Data_Transacao', 'Descricao_Banco', 'Valor_Efetivo', 'Tipo_Movimentacao'])

# Embaralhando as linhas do extrato bancário para não ficar na mesma ordem do ERP
df_banco = df_banco.sample(frac=1).reset_index(drop=True)

# 5. Exportando para CSV

pasta_atual = os.path.dirname(os.path.abspath(__file__))

caminho_erp = os.path.join(pasta_atual, 'base_erp.csv')
caminho_banco = os.path.join(pasta_atual, 'extrato_banco.csv')

df_erp.to_csv(caminho_erp, index=False, encoding='utf-8')
df_banco.to_csv(caminho_banco, index=False, encoding='utf-8')

print(f"Bases geradas com sucesso na pasta:\n{pasta_atual}")
