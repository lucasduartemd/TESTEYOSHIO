# Exercício 03: Organizador de Arquivos (Passo a Passo)

## O que você vai aprender
- Ler arquivos de pasta.
- Classificar por extensão.
- Mover automaticamente.

## Links que você vai usar
- PDF teste: https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf
- JPG teste: https://samplelib.com/lib/preview/jpeg/sample-640x426.jpg
- TXT teste: https://www.w3.org/TR/PNG/iso_8859-1.txt
- Criar repositório: https://github.com/new

## Preparação
1. Crie pasta `entrada/`.
2. Baixe os 3 arquivos de teste para dentro de `entrada/`.
3. Crie pastas destino:
   - `saida/imagens`
   - `saida/documentos`
   - `saida/outros`

## Parte A: Fazer no n8n
1. Crie workflow com **Manual Trigger**.
2. Adicione nó para listar arquivos da pasta `entrada/`.
3. Adicione regras por extensão:
   - `.jpg`/`.png` -> `saida/imagens`
   - `.pdf`/`.txt`/`.docx` -> `saida/documentos`
   - resto -> `saida/outros`
4. Use nó de mover arquivo.
5. Execute fluxo.
6. Confirme que cada arquivo foi para a pasta certa.

## Parte B: Fazer com Python/Codex (One Shot)
Use este prompt no Codex:

"Crie um `main.py` que leia arquivos da pasta `entrada/`, mova por extensão para `saida/imagens`, `saida/documentos` e `saida/outros`, e gere `relatorio.txt` com quantidade por categoria. O script deve criar pastas automaticamente se não existirem e ignorar erros sem parar todo o processo."

Como esse prompt ajuda:
- Define regras de classificação.
- Define estrutura de pastas.
- Define resultado final esperado (`relatorio.txt`).

## Parte C: Git (obrigatória)
1. `git init`
2. `git add .`
3. `git commit -m "feat: exercicio 03 organizador arquivos"`
4. Criar repo: https://github.com/new
5. `git remote add origin <URL_DO_REPO>`
6. `git branch -M main`
7. `git push -u origin main`

## Como saber se terminou
- Arquivos foram movidos corretamente.
- Relatório foi gerado.
- Projeto está no GitHub.

