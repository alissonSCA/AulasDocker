# Atividade — Multi-stage build e imagem segura (usuário não-root)

**Objetivo:** construir a mesma aplicação Go de dois jeitos, medir a diferença de tamanho, provar qual delas roda como `root` e, no desafio, produzir uma imagem ainda menor a partir de `scratch`.

**Ambiente:** um computador Linux com Docker por equipe.
**Imagens usadas:** `golang:1.21`, `golang:1.21-alpine`, `alpine:3.19`
**Arquivos:** pasta `exemplos/` deste repositório (`main.go`, `Dockerfile.tradicional`, `Dockerfile.multistage`). Copie a pasta para `~/multistage` no computador da equipe.

> Se aparecer `permission denied while trying to connect to the Docker daemon socket`, coloque `sudo` antes de cada comando `docker`.

```bash
cd ~/multistage
ls
```

**✅ Resultado esperado:** `Dockerfile.multistage  Dockerfile.tradicional  main.go`

---

## Parte 1 — Imagem tradicional (com o compilador dentro)

```bash
docker build -f Dockerfile.tradicional -t app-go:pesada .
docker images app-go
```

**✅ Resultado esperado:** `app-go:pesada` com **cerca de 800 MB** (o compilador Go e o Debian inteiro estão dentro da imagem).

---

## Parte 2 — Imagem multi-stage

```bash
docker build -f Dockerfile.multistage -t app-go:leve .
docker images app-go
```

**✅ Resultado esperado:** `app-go:leve` com **cerca de 15 MB**, mais de 95% menor que a pesada.

Compare as camadas:

```bash
docker history app-go:pesada
docker history app-go:leve
```

**✅ Resultado esperado:** na `leve` não há nenhuma camada do Go. Aparecem só a base `alpine:3.19`, o `adduser`, o `COPY --from=builder` (alguns MB, só o binário) e o `USER appuser`.

---

## Parte 3 — As duas funcionam igual

```bash
docker run -d --name teste-pesada -p 8081:8080 app-go:pesada
docker run -d --name teste-leve   -p 8082:8080 app-go:leve
curl http://localhost:8081
curl http://localhost:8082
```

**✅ Resultado esperado:** as duas respondem o mesmo texto:

```text
🚀 Servidor Go compilado com Multi-stage Build!
Container ID / Hostname: <id do container>
Ambiente: Produção Segura (Non-root)
```

---

## Parte 4 — Quem está rodando o processo?

```bash
docker exec teste-pesada id
docker exec teste-leve id
docker inspect -f 'Usuario: [{{.Config.User}}]' app-go:pesada
docker inspect -f 'Usuario: [{{.Config.User}}]' app-go:leve
```

**✅ Resultado esperado:**

| Comando | Resultado |
|---|---|
| `id` na pesada | `uid=0(root) gid=0(root) ...` → **inseguro** |
| `id` na leve | `uid=100(appuser) gid=101(appgroup) ...` (um número diferente de 0) → **seguro** |
| `Config.User` da pesada | `Usuario: []` (vazio = root) |
| `Config.User` da leve | `Usuario: [appuser]` |

---

## Parte 5 — Desafio: imagem a partir de `scratch`

`scratch` é uma imagem **vazia**: não tem shell, não tem `ls`, não tem nada. Como o binário Go é estático, ele roda sozinho.

Crie o arquivo `Dockerfile.scratch` completando as lacunas:

```dockerfile
FROM golang:1.21-alpine AS builder
WORKDIR /src
COPY main.go .
RUN CGO_ENABLED=0 go build -ldflags="-w -s" -o servidor main.go

FROM ________
COPY --from=________ /src/servidor /servidor
USER 10001
EXPOSE 8080
CMD ["________"]
```

> No `scratch` não existe o comando `adduser`, por isso o usuário é informado pelo número (`USER 10001`).

```bash
docker build -f Dockerfile.scratch -t app-go:scratch .
docker images app-go
docker run -d --name teste-scratch -p 8083:8080 app-go:scratch
curl http://localhost:8083
docker exec teste-scratch sh
```

**✅ Resultado esperado:**
- `app-go:scratch` com **menos de 10 MB**, a menor das três.
- O `curl` responde o mesmo texto da Parte 3.
- O `docker exec ... sh` **falha** com uma mensagem parecida com `exec: "sh": executable file not found in $PATH`. Não existe shell na imagem, o que dificulta a vida de um invasor.

<details>
<summary>Resposta das lacunas</summary>

```dockerfile
FROM scratch
COPY --from=builder /src/servidor /servidor
CMD ["/servidor"]
```
</details>

---

## Entrega — mostre ao professor

| Imagem | Tamanho | Usuário (`Config.User`) |
|---|---|---|
| `app-go:pesada` | ________ | ________ |
| `app-go:leve` | ________ | ________ |
| `app-go:scratch` | ________ | ________ |

E responda em uma frase cada:
1. Por que o compilador Go não aparece na imagem `leve`, se ele foi usado no build?
2. Que risco existe em rodar o processo do container como `root`?
3. Por que não dá para usar `docker exec ... sh` na imagem `scratch`?

---

## Limpeza

```bash
docker rm -f teste-pesada teste-leve teste-scratch
docker rmi app-go:pesada app-go:scratch
```

> Guarde a `app-go:leve`: ela é usada na atividade de registry.
