# Guia: backup e restore do sistema (não só do banco)

## Por que "do sistema"?

Um sistema no ar é feito de três partes. Se o backup guardar só uma, o restore devolve um sistema quebrado.

| Parte | Onde fica | Se faltar no backup... |
|---|---|---|
| **Banco de dados** | volume `<projeto>_pgdata` (container `db`) | Perde usuários, cadastros, votos, trocas, batalhas |
| **Arquivos enviados** (imagens) | volume `<projeto>_media` (container `web`) | O banco aponta para `capas/foto.png`... que não existe mais: imagens quebradas |
| **Projeto e configuração** | pasta do projeto: código, `docker-compose.yml`, `Dockerfile`, `.env` | Numa máquina nova você não sabe as senhas, a versão, os nomes dos volumes |

Por isso o `backup.sh` gera **um arquivo único** com as três partes:

```
backup_<projeto>_2026-12-01_0330.tar.gz
└── backup_<projeto>_2026-12-01_0330/
    ├── banco.sql        ← pg_dump do PostgreSQL
    ├── media.tar.gz     ← conteúdo do volume de imagens
    ├── projeto.tar.gz   ← código + compose + Dockerfile + .env
    └── LEIAME.txt       ← quando, onde e como restaurar
```

## O que o `backup.sh` faz, etapa por etapa

| Etapa | Comando principal | Por que assim |
|---|---|---|
| 1. Banco | `docker compose exec -T db pg_dump ...` | O `pg_dump` gera um retrato **consistente** do banco mesmo com o sistema rodando. O `-T` desliga o terminal interativo, que o cron não tem. |
| 2. Imagens | `docker run --rm -v <projeto>_media:/dados:ro alpine tar czf - ...` | Um container **temporário** monta o volume **somente leitura** e manda o `tar` pela saída padrão. Funciona até com o `web` parado. |
| 3. Projeto | `tar czf projeto.tar.gz --exclude=... .` | Guarda código e configuração (sem os próprios backups e logs). |
| 4. Pacote e retenção | `tar czf ...` e `ls -1t ... \| tail -n +8` | Junta tudo num arquivo com data e hora e apaga os mais antigos (padrão: mantém 7). |
| 5. Google Drive | `rclone copy ...` | Cópia **fora do computador**. Se o disco morrer, o backup sobrevive. |

> **Por que não copiar a pasta do volume do banco direto?** Copiar os arquivos internos do PostgreSQL com ele rodando
> pode gerar uma cópia corrompida. O `pg_dump` é o jeito certo de exportar.

## A regra 3-2-1

Profissionais de infraestrutura seguem a regra **3-2-1**: **3** cópias dos dados, em **2** mídias diferentes, sendo **1** fora do local.
No trabalho: os dados no ar (1), o backup na pasta `backups/` (2) e o backup no Google Drive (3, fora do local).

## Um backup que nunca foi restaurado não é backup

Só dá para confiar no backup depois de testar o restore. O `restore.sh`:

1. abre o pacote e confere se as três partes estão lá;
2. recupera o `.env` do backup, se ele não existir (máquina nova);
3. sobe o `db`, **apaga** o banco atual e carrega o `banco.sql`;
4. **apaga** as imagens atuais e devolve as do backup (usando a própria imagem da aplicação, para os arquivos voltarem com o dono certo);
5. sobe o `web` de novo.

```bash
./scripts/restore.sh backups/backup_<projeto>_2026-12-01_0330.tar.gz   # pede para digitar SIM
./scripts/restore.sh backup_<projeto>_2026-12-01_0330.tar.gz           # se não estiver aqui, baixa do Drive
```

---

## Cenários de desastre (registre para a apresentação)

Nada precisa ser feito ao vivo: a equipe executa os cenários antes e **registra as evidências**.

- **Prints** da tela antes, durante e depois (mostrando o navegador **e** o terminal), ou
- um **vídeo curto** (até 3 minutos) com o gravador de tela, ou
- a sessão do terminal gravada num arquivo: `script -q logs/cenario-b.txt` (para encerrar a gravação: `exit`).

Antes de cada cenário, **cadastre algo novo com imagem** e rode `./scripts/backup.sh`. Assim fica claro o que estava no backup.

### Cenário A — "Apagaram coisas pelo sistema"

```bash
# no navegador: exclua alguns cadastros e imagens (pelo /admin/, por exemplo)
./scripts/restore.sh backups/<backup-mais-recente>.tar.gz
```

**✅ Resultado esperado:** os cadastros e as imagens excluídos voltam.

### Cenário B — "Perdemos os volumes" (obrigatório)

```bash
docker compose down -v                 # apaga containers, rede E volumes: banco e imagens somem
docker volume ls | grep <projeto>      # nada aparece
./scripts/restore.sh backups/<backup-mais-recente>.tar.gz
```

**✅ Resultado esperado:** o sistema volta com os mesmos dados e as mesmas imagens de antes.

### Cenário C — "Computador novo" (bônus)

Simula a perda total do computador: só sobrou o backup no Google Drive.

```bash
docker compose down -v
docker rmi <projeto>-web:1.0
cd .. && mv <projeto> <projeto>-perdido            # "perdemos" a pasta inteira

mkdir <projeto> && cd <projeto>
rclone copy gdrive:backups-<projeto>/<backup>.tar.gz .       # baixa do Drive
tar xzf <backup>.tar.gz                                      # abre o pacote
tar xzf backup_*/projeto.tar.gz                              # recupera o projeto (código + .env)
rm -rf backup_*/
./scripts/restore.sh ./<backup>.tar.gz
```

**✅ Resultado esperado:** o sistema volta completo, com imagens, sem usar nada da pasta antiga.

---

## Conferindo depois do restore

```bash
docker compose ps                                            # db (healthy) e web Up
docker compose logs web | grep "banco já tem dados"          # não recarregou os dados de exemplo
docker compose exec db psql -U <projeto> -d <projeto> -c '\dt'
```

E no navegador: os cadastros da equipe estão lá e **as imagens abrem**.
