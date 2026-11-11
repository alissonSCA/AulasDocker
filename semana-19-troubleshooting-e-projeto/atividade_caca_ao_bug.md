# Atividade — Caça ao Bug: diagnosticando containers com problema

**Objetivo:** provocar seis defeitos comuns, descobrir a causa de cada um **usando os comandos de diagnóstico** e corrigir.

**Ambiente:** um computador Linux com Docker por equipe.
**Imagens usadas:** `alpine`, `nginx:alpine`
**Apoio:** `guia_troubleshooting.md` (tabela de códigos de saída e comandos).

> Se aparecer `permission denied while trying to connect to the Docker daemon socket`, coloque `sudo` antes de cada comando `docker`.

**Comandos de investigação que vocês podem usar:**

```bash
docker ps -a
docker logs <container>
docker inspect -f '{{.State.ExitCode}}' <container>
docker inspect -f '{{.State.OOMKilled}}' <container>
docker inspect -f '{{.State.Status}} {{.RestartCount}}' <container>
docker network inspect <rede>
```

**Como fazer:** para cada bug, rode o comando que provoca o defeito, investigue, preencha a linha da tabela de entrega e só depois abra o "Resultado esperado" para conferir.

---

## Bug 1 — O site que não fica no ar

```bash
docker run -d --name bug1 -p 8080:80 nginx:alpine nginx
docker ps -a --filter name=bug1
```

<details>
<summary>Resultado esperado</summary>

- `docker ps -a` mostra `Exited (0)` segundos depois de iniciar.
- **Causa:** o comando `nginx`, sem `daemon off`, coloca o servidor em segundo plano. O processo principal do container termina com sucesso (código 0) e o container para junto.
- **Correção:** `docker rm bug1 && docker run -d --name bug1 -p 8080:80 nginx:alpine` (o `CMD` padrão da imagem já usa `daemon off`).
- **Prova:** `docker ps` mostra `Up` e `curl http://localhost:8080` responde.
</details>

---

## Bug 2 — Comando que não existe

```bash
docker run --name bug2 alpine sh -c "pytohn --version"
docker ps -a --filter name=bug2
docker inspect -f '{{.State.ExitCode}}' bug2
```

<details>
<summary>Resultado esperado</summary>

- A saída mostra `sh: pytohn: not found`; o estado é `Exited (127)`.
- **Causa:** código **127** = comando não encontrado. Além do erro de digitação, a imagem `alpine` nem tem Python instalado.
- **Correção:** usar um comando que exista na imagem (ex.: `docker run --rm alpine sh -c "echo ok"`) ou uma imagem que tenha o programa.
</details>

---

## Bug 3 — O container que morre por falta de memória

```bash
docker run --name bug3 --memory 20m --memory-swap 20m alpine sh -c "dd if=/dev/zero bs=1M count=200 2>/dev/null | tail"
docker ps -a --filter name=bug3
docker inspect -f 'ExitCode={{.State.ExitCode}} OOMKilled={{.State.OOMKilled}}' bug3
```

<details>
<summary>Resultado esperado</summary>

- O estado é `Exited (137)` e o `inspect` mostra `ExitCode=137 OOMKilled=true`.
- **Causa:** o processo tentou usar ~200 MB com limite de 20 MB; o kernel o matou (137 = 128 + 9, sinal `SIGKILL`).
- **Correção:** aumentar o limite (`--memory 300m --memory-swap 300m`) ou corrigir o programa que consome memória demais.
- **Prova:** com o limite maior, o container termina com `Exited (0)`.
</details>

---

## Bug 4 — Reinicia sem parar

```bash
docker run -d --name bug4 --restart always alpine sh -c "echo iniciando; sleep 2; exit 1"
sleep 15
docker ps -a --filter name=bug4
docker inspect -f '{{.State.Status}} {{.RestartCount}}' bug4
docker logs bug4
```

<details>
<summary>Resultado esperado</summary>

- `docker ps -a` mostra `Restarting (1)` ou `Up 1 second`, e o `RestartCount` é maior que zero e só aumenta.
- Os logs mostram várias linhas `iniciando`, uma por tentativa.
- **Causa:** o processo sai com erro (código 1) e a política `--restart always` manda reiniciar para sempre.
- **Correção:** parar o laço com `docker update --restart=no bug4`, ler os logs e corrigir o comando. Depois, `docker rm -f bug4`.
</details>

---

## Bug 5 — Porta ocupada

```bash
docker run -d --name web-a -p 8090:80 nginx:alpine
docker run -d --name web-b -p 8090:80 nginx:alpine
docker ps -a --filter name=web-
```

<details>
<summary>Resultado esperado</summary>

- O segundo comando falha com uma mensagem contendo `Bind for 0.0.0.0:8090 failed: port is already allocated`.
- `docker ps -a` mostra `web-a` como `Up` e `web-b` como `Created` (nunca chegou a rodar).
- **Causa:** duas coisas não podem escutar na mesma porta do computador.
- **Correção:** `docker rm web-b && docker run -d --name web-b -p 8091:80 nginx:alpine`.
</details>

---

## Bug 6 — A aplicação não encontra o banco

```bash
docker network create rede-bug
docker run -d --name banco --network rede-bug alpine sleep 3600
docker run --rm --name app alpine ping -c 2 banco
```

<details>
<summary>Resultado esperado</summary>

- `ping: bad address 'banco'`.
- **Investigação:** `docker network inspect rede-bug` lista só o `banco`. O `app` foi criado sem `--network`, então ficou na rede padrão.
- **Correção:** `docker run --rm --name app --network rede-bug alpine ping -c 2 banco`.
- **Prova:** `2 packets received, 0% packet loss`.
</details>

---

## Entrega — tabela da equipe

| Bug | Estado / código que apareceu | Comando que revelou a causa | Causa | Correção |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |

---

## Limpeza

```bash
docker rm -f bug1 bug2 bug3 bug4 web-a web-b banco
docker network rm rede-bug
```
