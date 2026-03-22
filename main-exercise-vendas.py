import pandas as pd
import matplotlib.pyplot as plt

## formatação dos dados
vendas_df = pd.read_csv('vendas.csv')
vendas_resumo = vendas_df[['Data', 'Total_Venda']].copy()
vendas_resumo.columns = ['Data', 'Total']
z = vendas_resumo.isna().sum()
if z.Total > 0:
    print(f'ALERTA: DADOS DELETADOS ao detectar NaN em {z.Total} linhas.')
vendas_resumo.dropna(inplace=True)
qtd_vendas = vendas_resumo['Total'].nunique()
vendas_resumo['Data'] = pd.to_datetime(vendas_resumo['Data'], format='%d/%m/%Y')
vendas_resumo.sort_values('Data', ascending=True, inplace=True)
vendas_resumo['Total'] = vendas_resumo['Total'].astype(float)
vendas_resumo.to_csv('VENDAS_RESUMO.csv', index=False)

## análise dos dados
media = vendas_resumo['Total'].mean()
minimo = vendas_resumo['Total'].min()
maximo = vendas_resumo['Total'].max()
data_max = vendas_resumo.loc[vendas_resumo['Total'].idxmax(), 'Data']
data_min = vendas_resumo.loc[vendas_resumo['Total'].idxmin(), 'Data']
data_inicial = vendas_resumo['Data'].min()
data_final = vendas_resumo['Data'].max()
print(f'valor médio das {qtd_vendas} vendas realizadas = R$ {media: .2f} no período de {data_inicial} até {data_final}.')
print(f'valor mínimo das vendas = R$ {minimo: .2f} no dia {data_min}')
print(f'valor máximo das vendas = R$ {maximo: .2f} no dia {data_max}')

## gráfico
plt.figure(figsize = (12, 3))
plt.plot(vendas_resumo['Data'], vendas_resumo['Total'], label = 'Venda', color = 'blue')
plt.title('Valor das vendas realizadas de 2021 até 2023')
plt.xlabel('Data')
plt.ylabel('Venda')
plt.legend()
plt.grid(True)
plt.show()