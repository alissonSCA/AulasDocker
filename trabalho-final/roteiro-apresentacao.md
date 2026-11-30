# Roteiro da apresentação

**8 a 10 minutos por equipe. Nada é feito ao vivo:** a equipe mostra as **evidências** que registrou (prints, trechos do log
ou um vídeo curto) e explica cada uma. Todos os integrantes falam.

| # | Mostre | Evidência |
|:---:|---|---|
| 1 | O projeto e a arquitetura | Desenho: 2 containers, 1 rede, 2 volumes, 1 porta |
| 2 | O ambiente no ar | Print de `docker compose ps` e `docker network inspect <projeto>-net` |
| 3 | O sistema em uso | Prints com dados e imagens da equipe |
| 4 | O agendamento | Print de `crontab -l` (madrugada) e do `logs/backup.log` com execuções do cron |
| 5 | O backup no Drive | Print do `backup.sh` terminando e da pasta no Google Drive |
| 6 | O restore (cenário B) | Prints ou vídeo: antes → `down -v` → `restore.sh` → dados **e** imagens de volta |
| 7 | Perguntas | — |

## Checklist das evidências

- [ ] `.env` com senhas próprias (nada de `troque-esta-...`)
- [ ] `restart: unless-stopped` nos dois serviços
- [ ] Dados da equipe cadastrados, **com imagens**
- [ ] `crontab -l` no horário da madrugada (sem o teste `*/2`)
- [ ] `logs/backup.log` com pelo menos uma execução feita pelo cron
- [ ] Backup chegando no Drive e pasta compartilhada com o professor
- [ ] Cenário B registrado (prints ou vídeo)

## Dicas

- Em cada print, deixe aparecer **data e hora** (ou rode `date` antes do comando).
- Mostre o terminal com a fonte grande (`Ctrl` + `+`) para o print ficar legível.
- Explique **por que** cada coisa funciona, não só o que aparece na tela: é isso que a banca vai perguntar.
