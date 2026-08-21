# Automação de Aprovação em Planilha

Script em Python que lê uma planilha Excel com notas de alunos e gera automaticamente uma nova coluna indicando se cada um foi aprovado ou reprovado.

## O que o código faz

- Lê o arquivo `planilha.xlsx`, que deve conter uma coluna chamada `nota`.
- Cria uma nova coluna `resultado`: `aprovado` para nota maior ou igual a 7, `reprovado` para nota menor que 7.
- Salva o resultado em um novo arquivo, `python_novo.xlsx`.
- Exibe a tabela final no terminal.

## Como rodar

Pré-requisitos: [Python](https://www.python.org/) instalado.

Instale as dependências:

```bash
pip install -r requirements.txt
```

Coloque um arquivo chamado `planilha.xlsx` na mesma pasta do script, com pelo menos uma coluna chamada `nota`. Exemplo:

| nome  | nota |
|-------|------|
| Ana   | 8    |
| Bruno | 5    |

Depois execute:

```bash
python automacao.py
```

O script vai gerar o arquivo `python_novo.xlsx` com a coluna `resultado` adicionada, e mostrar a tabela no terminal.

## Saída esperada no terminal

```
   nome  nota resultado
0   Ana     8  aprovado
1 Bruno     5 reprovado
planilha criada com sucesso
```

## Conceitos praticados

- Leitura e escrita de arquivos Excel com `pandas`
- Criação de colunas com `apply()` e `lambda`
- Lógica condicional aplicada a uma coluna inteira (vetorizada)

## Tecnologias

- Python 3
- [pandas](https://pandas.pydata.org/)
- [openpyxl](https://openpyxl.readthedocs.io/) (necessário para ler/escrever `.xlsx`)

## Licença

Este projeto está sob a licença MIT.
