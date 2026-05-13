# Exercício 05: Backup Automatizado (Passo a Passo)

## O que você vai aprender
- Compactar pasta em `.zip`.
- Manter retenção (últimos 7 backups).
- Automatizar execução.

## Links que você vai usar
- Task Scheduler (Windows): https://learn.microsoft.com/windows/win32/taskschd/task-scheduler-start-page
- Criar repositório: https://github.com/new
- Cron node n8n: https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.cron/

## Preparação
1. Crie pasta `dados/` com alguns arquivos.
2. Crie pasta `backups/`.

## Parte A: Fazer no n8n
1. Crie workflow com **Cron** diário.
2. Adicione passo para compactar `dados/`.
3. Nome do arquivo: `backup-YYYYMMDD-HHMM.zip`.
4. Salve em `backups/`.
5. Liste todos os backups.
6. Ordene por data e mantenha só os 7 mais novos.
7. Apague os demais.
8. Execute manualmente para testar.

## Parte B: Fazer com Python/Codex (One Shot)
Use este prompt no Codex:

"Crie um `main.py` que compacte a pasta `dados/` em `backups/backup-YYYYMMDD-HHMM.zip`, mantenha apenas os 7 backups mais recentes e apague os antigos com segurança. O script deve criar `backups/` se não existir e registrar no terminal quais arquivos foram removidos."

Como esse prompt ajuda:
- Define formato do backup.
- Define política de retenção (7 arquivos).
- Define transparência (log do que foi removido).

## Parte C: Git (obrigatória)
1. `git init`
2. `git add .`
3. `git commit -m "feat: exercicio 05 backup automatizado"`
4. Criar repo: https://github.com/new
5. `git remote add origin <URL_DO_REPO>`
6. `git branch -M main`
7. `git push -u origin main`

## Como saber se terminou
- Backup zip é criado.
- Só 7 backups ficam na pasta.
- Projeto está no GitHub.

