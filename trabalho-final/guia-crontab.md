# Guia: agendando tarefas com o `cron`

O **cron** é o "despertador" do Linux: um serviço que fica rodando o tempo todo e, a cada minuto, confere se alguma
tarefa agendada chegou na hora. Cada usuário tem a sua lista de tarefas, a **crontab**.

## Os comandos

| Comando | O que faz |
|---|---|
| `crontab -e` | Edita a sua crontab (na primeira vez pergunta o editor: escolha o `nano`) |
| `crontab -l` | Mostra a sua crontab |
| `crontab -r` | ⚠️ **Apaga** a crontab inteira, sem perguntar. Cuidado: fica do lado do `-e` no teclado |
| `systemctl status cron` | Confere se o serviço do cron está rodando |

## O formato de uma linha

```
┌───────────── minuto        (0-59)
│ ┌─────────── hora          (0-23)
│ │ ┌───────── dia do mês    (1-31)
│ │ │ ┌─────── mês           (1-12)
│ │ │ │ ┌───── dia da semana (0-7; 0 e 7 = domingo)
│ │ │ │ │
30 3 * * *  /home/aluno/trabalho-final/projetos/animelist/scripts/backup.sh >> /home/aluno/trabalho-final/projetos/animelist/logs/backup.log 2>&1
```

Leia da esquerda para a direita: **"no minuto 30, da hora 3, de qualquer dia, de qualquer mês, em qualquer dia da semana"**,
ou seja, todo dia às 3h30 da manhã.

| Símbolo | Significado | Exemplo |
|:---:|---|---|
| `*` | qualquer valor | `* * * * *` = todo minuto |
| `,` | lista | `0 2,4 * * *` = às 2h e às 4h |
| `-` | intervalo | `0 3 * * 1-5` = 3h, de segunda a sexta |
| `/` | "a cada" | `*/15 * * * *` = a cada 15 minutos |

## Exemplos

| Linha | Quando roda |
|---|---|
| `0 3 * * *` | Todo dia às 3h00 |
| `30 2 * * *` | Todo dia às 2h30 |
| `0 4 * * 0` | Todo domingo às 4h00 |
| `0 1 1 * *` | Dia 1º de cada mês, à 1h00 |
| `*/2 * * * *` | A cada 2 minutos (só para **testar**) |
| `@daily` | Uma vez por dia, à meia-noite (atalho) |

> Ferramenta para conferir: [crontab.guru](https://crontab.guru) traduz a linha para uma frase.

## As quatro regras de ouro do cron

1. **Caminho absoluto em tudo.** O cron não começa na pasta do projeto. Descubra o caminho com `pwd` dentro da pasta.
2. **O cron tem um `PATH` mínimo.** Programas como `docker` e `rclone` podem "sumir". O `backup.sh` já resolve isso
   com uma linha `export PATH=...` no começo.
3. **Guarde a saída num log.** Sem `>> arquivo.log 2>&1`, a saída se perde e você não tem como provar que rodou.
   - `>>` acrescenta ao final do arquivo (`>` apagaria o log a cada execução)
   - `2>&1` manda também as mensagens de **erro** para o mesmo arquivo
4. **O script precisa poder ser executado:** `chmod +x scripts/backup.sh`.

## Passo a passo no Trabalho Final

```bash
cd trabalho-final/projetos/<projeto>
pwd                              # copie o caminho completo
./scripts/backup.sh              # 1) funciona na mão? Se não, o cron também não vai funcionar
crontab -e                       # 2) cole a linha do scripts/crontab.exemplo, já preenchida
crontab -l                       # 3) confira
```

### Testando sem esperar a madrugada

1. Coloque temporariamente `*/2 * * * *` no lugar do horário.
2. Espere 2 a 4 minutos e veja o log: `tail -f logs/backup.log` (saia com `Ctrl+C`).
3. Funcionou? **Volte para o horário da madrugada** com `crontab -e`.

**✅ Resultado esperado:** o log mostra blocos `==== Backup de ... iniciado ====` com o horário de cada execução.

### Conferindo se o cron chamou o script

```bash
grep CRON /var/log/syslog | tail          # Ubuntu/Debian
journalctl -u cron --since today          # alternativa
timedatectl                               # o fuso horário do computador está certo?
```

## Pegadinhas

| Problema | Por quê | Solução |
|---|---|---|
| Funciona na mão, mas não no cron | Caminho relativo ou `PATH` | Caminho absoluto; `export PATH` no script |
| Log vazio | Faltou o `2>&1` ou o caminho do log está errado | Revise a linha; a pasta `logs/` precisa existir |
| `permission denied` | Script sem permissão de execução | `chmod +x scripts/*.sh` |
| `permission denied ... docker.sock` | Usuário fora do grupo `docker` | `sudo usermod -aG docker $USER` e entrar de novo |
| Rodou em horário estranho | Fuso horário do computador | `timedatectl` (o cron usa o horário do sistema) |
| Não rodou de madrugada | **Computador desligado ou suspenso** | O cron só roda com a máquina ligada. Deixe-a ligada na noite do teste |

> **Sobre o computador ligado:** se o computador da equipe for desligado à noite, a execução da madrugada não acontece.
> Para a apresentação, o log precisa mostrar **pelo menos uma execução feita pelo cron** (pode ser a do teste com `*/2`)
> e a crontab precisa estar **no horário da madrugada**. Mostrar também uma execução real de madrugada vale bônus.
