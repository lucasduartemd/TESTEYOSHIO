# Exercício 04: Consolidador de CSVs (Passo a Passo)

## O que você vai aprender
- Ler vários CSVs.
- Validar colunas obrigatórias.
- Separar dados válidos e inválidos.

## Links que você vai usar
- CSV de exemplo: https://people.sc.fsu.edu/~jburkardt/data/csv/addresses.csv
- Gerador de CSV: https://www.convertcsv.com/generate-test-data.htm
- Criar repositório: https://github.com/new

## Preparação
1. Crie pasta `inputs/`.
2. Coloque 2 ou 3 CSVs nela.
3. Garanta que alguns tenham colunas `name` e `email`.
4. Deixe pelo menos 1 CSV com erro de coluna para teste.

## Parte A: Fazer no n8n
1. Crie workflow com **Manual Trigger**.
2. Adicione nó para ler todos CSVs de `inputs/`.
3. Adicione lógica de validação:
   - tem `name` e `email` -> válido
   - não tem -> erro
4. Salve válidos em `output/consolidado.csv`.
5. Salve inválidos em `output/erros.csv`.
6. Execute e confira os dois arquivos.

## Parte B: Fazer com Python/Codex (One Shot)
Use este prompt no Codex:

"Crie um `main.py` para ler todos os CSVs de `inputs/`, validar se têm colunas `name` e `email`, salvar linhas válidas em `output/consolidado.csv` e inválidas em `output/erros.csv`. O script deve informar no terminal total de válidos e inválidos e criar `requirements.txt` se necessário."

Como esse prompt ajuda:
- Define claramente critério de validação.
- Define dois arquivos de saída.
- Define métrica final para checagem rápida.

## Parte C: Git (obrigatória)
1. `git init`
2. `git add .`
3. `git commit -m "feat: exercicio 04 consolidador csv"`
4. Criar repo: https://github.com/new
5. `git remote add origin <URL_DO_REPO>`
6. `git branch -M main`
7. `git push -u origin main`

## Como saber se terminou
- Arquivo consolidado existe.
- Arquivo de erros existe.
- Repositório publicado.

