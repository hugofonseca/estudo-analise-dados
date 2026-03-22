import pandas as pd
import matplotlib.pyplot as plt

alunos20261_df = pd.read_csv('ingressantesgraduacao_2026_1.csv', 
sep = ';', 
quotechar='"', 
skipinitialspace=True, 
encoding="utf-8")

alunos20261_df.to_csv('ingressantesgraduacao_2026_1_normalizado.csv', sep=',', index=True)

alunos20261_normalizado_df = pd.read_csv('ingressantesgraduacao_2026_1_normalizado.csv')

alunos20261_resumo = alunos20261_normalizado_df[['NOME_CURSO', 'QTD_ALUNOS']].copy()

alunos20261_resumo.columns = ['Curso', 'Qtd ingressantes']

alunos20261_resumo['Curso'] = alunos20261_resumo['Curso'].str.strip()

top1 = alunos20261_resumo.loc[alunos20261_resumo['Qtd ingressantes'].idxmax(), 'Curso']
print(f'O curso com mais ingressantes em 2026/1 foi {top1}.')

