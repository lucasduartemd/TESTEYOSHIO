# Exercício 02: Monitoramento de Site (Passo a Passo)

## O que você vai aprender
- Verificar se um site está online.
- Enviar alerta quando cair.
- Registrar histórico.

## Links que você vai usar
- Site online: https://example.com/
- Simular erro: https://httpstat.us/500
- Webhook para testes: https://webhook.site/
- Criar repositório: https://github.com/new

## Parte A: Fazer no n8n
1. Abra o n8n e crie um workflow.
2. Adicione **Cron** (a cada 5 minutos).
3. Adicione **HTTP Request** para URL monitorada.
4. Primeiro teste com `https://example.com/`.
5. Adicione nó **IF** com regra:
   - Se status code **igual a 200** = OK.
   - Se diferente = erro.
6. Abra https://webhook.site/ e copie sua URL única.
7. No caminho de erro, adicione **HTTP Request (POST)** para webhook.site com mensagem de alerta.
8. Execute e teste com `https://httpstat.us/500`.
9. Confirme que alerta chegou no webhook.site.

## Parte B: Fazer com Python/Codex (One Shot)
Use este prompt no Codex:

"Crie um `main.py` em Python para monitorar uma URL configurável. O script deve fazer GET, e se o status for diferente de 200 enviar POST para uma URL de webhook, além de salvar cada execução em `status_history.json` com data, URL e status. Inclua instruções de execução e `requirements.txt`."

Como esse prompt ajuda:
- Define condição de alerta (`status != 200`).
- Define integração externa (webhook).
- Define rastreabilidade (histórico em JSON).

## Parte C: Git (obrigatória)
1. `git init`
2. `git add .`
3. `git commit -m "feat: exercicio 02 monitoramento site"`
4. Criar repo: https://github.com/new
5. `git remote add origin <URL_DO_REPO>`
6. `git branch -M main`
7. `git push -u origin main`

## Como saber se terminou
- Alerta chega quando site falha.
- Histórico foi salvo.
- Repo está no GitHub.

