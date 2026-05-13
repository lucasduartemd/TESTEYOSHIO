# Exercício 01: API para CSV (Passo a Passo)

## O que você vai aprender
- Chamar uma API pública.
- Transformar resposta em CSV.
- Versionar com Git e enviar para GitHub.

## Links que você vai usar
- API: https://jsonplaceholder.typicode.com/users
- Criar repositório: https://github.com/new
- n8n HTTP Request: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest/

## Parte A: Fazer no n8n
1. Abra o n8n e clique em **New Workflow**.
2. Adicione o nó **Manual Trigger**.
3. Adicione o nó **HTTP Request**.
4. No HTTP Request, configure:
   - Method: `GET`
   - URL: `https://jsonplaceholder.typicode.com/users`
5. Clique em **Execute step** e veja se retornou uma lista de usuários.
6. Adicione um nó **Set** para manter só estes campos:
   - `name`
   - `email`
   - `phone`
7. Adicione um nó **Spreadsheet File** (ou equivalente CSV no seu n8n).
8. Configure para saída em CSV.
9. Execute o workflow e salve o arquivo como `dados.csv`.
10. Valide se o CSV tem colunas e linhas dos usuários.

## Parte B: Fazer com Python/Codex (One Shot)
Use este prompt no Codex para pedir tudo de uma vez:

"Crie um script Python `main.py` que faça GET em `https://jsonplaceholder.typicode.com/users`, extraia `name`, `email` e `phone`, salve em `output/dados.csv` (criando a pasta se não existir), trate erro de rede com mensagem clara e me mostre no final quantas linhas foram gravadas. Também crie `requirements.txt` com as dependências mínimas."

Como esse prompt ajuda:
- Define entrada (URL da API).
- Define saída (arquivo CSV e pasta).
- Define regras de qualidade (tratamento de erro e resumo final).

## Parte C: Git (obrigatória)
1. No terminal da pasta do exercício: `git init`
2. `git add .`
3. `git commit -m "feat: exercicio 01 api para csv"`
4. Crie um repo no GitHub: https://github.com/new
5. Copie a URL do repo e rode: `git remote add origin <URL_DO_REPO>`
6. `git branch -M main`
7. `git push -u origin main`

## Como saber se terminou
- Existe arquivo CSV com dados reais.
- Projeto está no GitHub com commit e push.

