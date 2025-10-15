import pandas as pd
import matplotlib.pyplot as plt


tab1 = pd.read_csv('HistIngresso.csv', sep=',')


cursos_desejados = [
    'SISTEMAS DE INFORMAÇÃO - Bacharelado',
    'CIÊNCIA DA COMPUTAÇÃO - Bacharelado',
    'CURSO SUPERIOR DE TECNOLOGIA EM SISTEMAS PARA INTERNET',
    'SISTEMAS DE INFORMAÇÃO',
    'CURSO SUPERIOR DE TECNOLOGIA EM REDES DE COMPUTADORES',
    'ENGENHARIA DE COMPUTAÇÃO'
]

anos_desejados = [2020, 2021, 2022, 2023, 2024, 2025]

centros_desejados = ['CT']

data2 = tab1[tab1['Centro'].isin(centros_desejados) & tab1['AnoIngresso'].isin(anos_desejados)]
data = tab1[tab1['NomeCurso'].isin(cursos_desejados) & tab1['AnoIngresso'].isin(anos_desejados)]

data.to_csv('ingressantes_filtrados.csv', index=False)

agrupado = data.groupby(['AnoIngresso', 'NomeCurso', 'Sexo'])['QtAlunos'].sum().reset_index()
agrupado2 = data2.groupby(['AnoIngresso', 'Centro', 'Sexo'])['QtAlunos'].sum().reset_index()

for curso in agrupado2['Centro'].unique():
    subset = agrupado2[agrupado2['Centro'] == curso]
    pivot = subset.pivot(index='AnoIngresso', columns='Sexo', values='QtAlunos').fillna(0)

    pivot.plot(kind='bar', figsize=(10, 6), color = {'F': 'violet', 'M': 'green'})
    plt.title(f'Ingressantes por Ano e Sexo - {curso}')
    plt.xlabel('Ano de Ingresso')
    plt.ylabel('Quantidade de Alunos')
    plt.legend(title='Sexo')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

for curso in agrupado['NomeCurso'].unique():
    subset = agrupado[agrupado['NomeCurso'] == curso]
    pivot = subset.pivot(index='AnoIngresso', columns='Sexo', values='QtAlunos').fillna(0)

    pivot.plot(kind='bar', figsize=(10, 6), color = {'F': 'purple', 'M': 'orange'})
    plt.title(f'Ingressantes por Ano e Sexo - {curso}')
    plt.xlabel('Ano de Ingresso')
    plt.ylabel('Quantidade de Alunos')
    plt.legend(title='Sexo')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()