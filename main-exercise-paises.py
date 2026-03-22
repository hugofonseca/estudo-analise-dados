import pandas as pd
import matplotlib.pyplot as plt

paises_df = pd.read_csv('paises_simples.csv')

plt.bar(paises_df['sigla'], paises_df['extensao'])
plt.title('Distribuição do tamanho dos países')
plt.xlabel('sigla')
plt.ylabel('extensao')
plt.show()