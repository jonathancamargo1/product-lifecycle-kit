---
status: approved
---

# Contrato público do product-lifecycle-kit v2

Contrato da issue #5. As sete decisões foram aprovadas antes da implementação.

## 1. Layout instalado

Na raiz do projeto consumidor ficam `AGENTS.md` e `CLAUDE.md`. O núcleo
executável fica em `bin/lifecycle/` e o processo em `docs/_process/`.
A instalação e o update devem ser verificados no projeto consumidor.
A organização interna da distribuição pode mudar sem alterar esse contrato.

## 2. Entrada do Claude Code

`CLAUDE.md` importa `@AGENTS.md` e exige a saída de `session-open` no
contexto antes do trabalho. Este comportamento substitui a exigência de
uma frase literal. As regras comuns continuam em `AGENTS.md`.

## 3. Estado da sessão

Em `docs/STATE.md`, os três campos são obrigatórios inclusive antes da
primeira sessão. Um novo projeto começa com `session_counter: 0`,
`session_open: false` e `session_agent: null`. A abertura incrementa o
contador uma vez, marca a sessão aberta e identifica o agente como
`codex`, `claude-code` ou `human`. Uma nova abertura enquanto a sessão
estiver aberta deve falhar sem substituir o agente. O fechamento bem-sucedido
marca a sessão fechada e preserva o vínculo com o handoff.

## 4. Painel de área

O script regenera cada `docs/areas/<area>/README.md` a partir de
`docs/STATE.md` e dos metadados dos artefatos. Nenhum gate lê status do
painel. Editar uma linha do painel e regenerá-lo deve recuperar a vista
correta sem modificar as fontes.

## 5. Garantias comuns

O núcleo ou os hooks Git comuns aplicam cada garantia, inclusive quando
a instalação usa `--adapters none`. O adaptador pode avisar ou recusar
antes. O mesmo commit inválido deve ser recusado com ou sem adaptador.
Somente uma pessoa pode aprovar um gate.

## 6. Templates e migração

A única árvore ativa é `docs/_process/templates/`. A migração reconcilia
os 16 templates antigos com os 21 canônicos e preserva alterações locais.
Se não puder conciliar uma alteração, interrompe a operação e restaura o
estado anterior. O backup recuperável pode ficar no diretório comum do Git,
resolvido por `git rev-parse --git-common-dir`. Ele nunca participa da
descoberta de templates e permanece até validação humana da migração.

## 7. Compatibilidade mínima

Git 2.31+, Python 3.9+ sem pacotes externos e Bash 3.2+ em Windows,
Linux e macOS. A matriz deve verificar clone, worktree, hooks personalizados,
update com LF e CRLF, rollback e propagação de falhas das provas.
Uma execução local não demonstra compatibilidade nos demais sistemas.

## Registro de aceite

Jonathan Camargo (jonathancamargo1), em 27/12/2026, sobre a revisão
d92c9e01104da62470c39e5ae0017ae8fe8981f4 do PR #11, na sessão Codex
01a2b916-4262-71d3-ac8f-4d93db342284 da issue #5, declarou
"Aprovo a especificação d92c9e0 para implementação e testes".
Pilotos, release e alterações de proteção de branch exigem decisões próprias.
