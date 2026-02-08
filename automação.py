import pandas as pd
#ler planilha
arquivo = pd.read_excel('planilha.xlsx')
#cria coluna automatica
arquivo['resultado'] = arquivo['nota'].apply(
    lambda x: 'aprovado' if x >= 7 else 'reprovado'
)
#salvar na planilha
arquivo.to_excel('python_novo.xlsx', index=False)
print(arquivo)
print('planilha criada com sucesso')
