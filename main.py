# leitura de csv, criação de data frame, formatação do data frame, análise dos dados e plota gráfico

import pandas as pd
import matplotlib.pyplot as plt

# formatar dados
vale3_df = pd.read_csv('analise-dados/VALE3.csv')
vale3_resumo = vale3_df[['Data', 'Último']].copy()
vale3_resumo.columns = ['Data', 'Fechamento']
vale3_resumo['Data'] = vale3_resumo['Data'].str.replace('.','/')
vale3_resumo['Data'] = pd.to_datetime(vale3_resumo['Data'], format='%d/%m/%Y')
## comando de ordenar valores abaixo depende do comando acima que converte dados da coluna Data para o padrão do pandas
vale3_resumo.sort_values('Data', ascending=True, inplace=True)
vale3_resumo['Fechamento'] = vale3_resumo['Fechamento'].str.replace(',','.').astype(float)
## comando abaixo apenas cria cópia do csv original incluindo as novas formataçoes
vale3_resumo.to_csv('VALE3_RESUMO.csv', index = False)

"""
### simples bloco de teste
vale3_resumo_novaCopia = vale3_resumo.copy()
print(vale3_resumo_novaCopia)
print(vale3_resumo)
##vale3_resumo_novaCopia.to_csv('VALE3_RESUMO_novaCopia.csv', index = False)
"""

# obter média dos valores da coluna Fechamento
media_Fechamento = vale3_resumo['Fechamento'].mean()

# obter o valor mínimo e máximo da coluna Fechamento
maximo_Fechamento = vale3_resumo['Fechamento'].max()
mininmo_Fechamento = vale3_resumo['Fechamento'].min()

# obter valor na coluna Data correspondente ao valor máximo da coluna Fechamento
data_VmaxColFechamento = vale3_resumo.loc[vale3_resumo['Fechamento'].idxmax(), 'Data']
count_VmaxColFechamento = 0
data_VminColFechamento = vale3_resumo.loc[vale3_resumo['Fechamento'].idxmin(), 'Data']
count_VminColFechamento = 0

# determinar se há recorrência dos valores mínimo e máximo na série de dados da coluna Fechamento
for valor in vale3_resumo['Fechamento']:
    if valor == vale3_resumo['Fechamento'].max():
        count_VmaxColFechamento += 1
    elif valor == vale3_resumo['Fechamento'].min():
        count_VminColFechamento += 1


# testar operação de compra de ações e venda para calcular se houve lucro ou prejuízo
quantidade_acoes = 1
index_DataCompra = vale3_resumo.iloc[1]['Data']
index_DataVenda = vale3_resumo.iloc[245]['Data']
valor_compra = quantidade_acoes * vale3_resumo.iloc[1]['Fechamento']
valor_venda = quantidade_acoes * vale3_resumo.iloc[245]['Fechamento']
resultado = valor_venda - valor_compra

# exibir resultados
print(f'preço médio das ações = R$ {media_Fechamento: .2f} ')
print(f'preço máximo das ações = R$ {maximo_Fechamento: .2f} no dia {data_VmaxColFechamento} houve {count_VmaxColFechamento} ocorrências desse preço.')
print(f'preço mínimo das ações = R$ {mininmo_Fechamento: .2f} no dia {data_VminColFechamento} houve {count_VminColFechamento} ocorrências desse preço.')
## converter a coluna 'Data' para string 'DD/MM/YYYY' e mostrar no console
vale3_resumo['Data'] = vale3_resumo['Data'].dt.strftime('%d/%m/%Y')
index_DataCompra = vale3_resumo.iloc[1]['Data']
index_DataVenda = vale3_resumo.iloc[245]['Data']
print(f'O investidor pagou R$ {valor_compra: .2f} {'na ação' if quantidade_acoes == 1 else 'nas ações'} em {index_DataCompra} e teve {'lucro' if resultado > 0 else 'prejuízo'} de R$ {abs(resultado): .2f} ao vender em {index_DataVenda}.')

# criar gráfico da evolução dos preços ao longo do tempo
vale3_resumo['Data'] = pd.to_datetime(vale3_resumo['Data'], format='%d/%m/%Y')
plt.figure(figsize = (12, 6))
plt.plot(vale3_resumo['Data'], vale3_resumo['Fechamento'], label = 'Fechamento', color = 'blue')
plt.title('Preço de fechamento das ações da VALE3 no período')
plt.xlabel('Data')
plt.ylabel('Preço de Fechamento')
plt.legend()
plt.grid(True)
plt.show()