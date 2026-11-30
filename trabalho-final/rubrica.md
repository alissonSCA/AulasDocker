# Rubrica — Trabalho Final

**Equipes de 2 a 4 · vale 10,0 · entrega e apresentação até 11/12/2026**

| # | Critério | Peso | O que o professor confere |
|:---:|---|:---:|---|
| 1 | **Ambiente no ar** | 2,0 | Sobe com `docker compose up -d --build`; `db (healthy)` e `web Up`; dois containers na rede `<projeto>-net`; banco **sem** porta publicada; volumes `_pgdata` e `_media`; `restart: unless-stopped` nos dois serviços; `.env` com senhas próprias |
| 2 | **Sistema em uso** | 1,0 | Funciona no navegador; a equipe cadastrou dados próprios **com imagens** |
| 3 | **Backup completo** | 2,0 | `backup.sh` gera o arquivo com data contendo `banco.sql`, `media.tar.gz` e `projeto.tar.gz`; retenção funcionando; a equipe explica cada etapa |
| 4 | **Agendamento no cron** | 1,5 | Linha na crontab **de madrugada**, com caminho absoluto e log (`>> ... 2>&1`); o log mostra pelo menos uma execução feita pelo cron |
| 5 | **Google Drive** | 1,5 | rclone com cliente próprio; o backup chega no Drive pelo próprio `backup.sh`; pasta compartilhada com o professor |
| 6 | **Restore completo** | 1,5 | Evidências do cenário B (`down -v` → `restore.sh`), em prints ou vídeo: dados **e** imagens de volta |
| 7 | **Domínio** | 0,5 | Explicação das evidências e respostas às perguntas, com o porquê |
| | **Total** | **10,0** | |

## Bônus (até +1,0, sem passar de 10,0)

| Bônus | Valor |
|---|:---:|
| Evidências do cenário C: restore numa pasta nova a partir do arquivo baixado do Drive | +0,5 |
| Log com uma execução real **de madrugada** | +0,25 |
| Retenção também no Drive ou backup criptografado | +0,25 |

## Descontos

| Situação | Desconto |
|---|:---:|
| Senhas padrão do `.env.example` (`troque-esta-senha`) no ambiente apresentado | −0,5 |
| Banco com porta publicada no computador | −0,5 |
| Restore só do banco (imagens quebradas depois do restore) | critério 6 vale no máximo 0,5 |
| Entrega ou apresentação depois de 11/12/2026 sem combinar com o professor | conforme regra da disciplina |

## Perguntas que a banca pode fazer

- Por que o banco não tem `ports`? Como o `web` chega nele?
- O que tem em cada um dos três arquivos dentro do backup? O que aconteceria sem o `media.tar.gz`?
- Por que o `backup.sh` usa `docker compose exec -T`? O que é o `-T`?
- Por que a linha do cron usa caminho absoluto e termina com `2>&1`?
- O que acontece com o backup da madrugada se o computador estiver desligado?
- Por que criar um cliente próprio no Google Cloud? O que muda com o app em "Teste"?
- O que faz o `docker compose down -v` que o `docker compose down` não faz?
- O que é a regra 3-2-1? O trabalho de vocês cumpre?
