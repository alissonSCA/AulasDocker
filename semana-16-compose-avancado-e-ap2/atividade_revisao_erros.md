# Atividade de Revisão — Encontre e corrija o erro

**Objetivo:** revisar volumes, Dockerfile, redes e Compose identificando erros em trechos reais e **provando a correção no computador**.

**Ambiente:** um computador Linux com Docker por equipe.
**Imagens usadas:** `ubuntu:22.04`, `alpine`, `nginx:alpine`, `postgres:15-alpine`

**Como fazer cada item:**
1. Leia o trecho e escreva qual é o erro.
2. Rode o trecho no computador e anote a mensagem ou o comportamento que aparece.
3. Corrija, rode de novo e confirme que funcionou.

Crie uma pasta para cada item (`mkdir -p ~/revisao/item1 && cd ~/revisao/item1`, e assim por diante).

> Se aparecer `permission denied while trying to connect to the Docker daemon socket`, coloque `sudo` antes de cada comando `docker`.

---

## Item 1 — Dockerfile que não constrói

```dockerfile
FROM ubuntu:22.04
RUN apt-get install -y curl
```

```bash
docker build -t item1 .
```

| Qual o erro? | Mensagem que apareceu | Correção |
|---|---|---|
| | | |

---

## Item 2 — Container que para logo depois de iniciar

```dockerfile
FROM ubuntu:22.04
RUN apt-get update && apt-get install -y nginx && rm -rf /var/lib/apt/lists/*
CMD ["nginx"]
```

```bash
docker build -t item2 .
docker run -d --name item2 -p 8080:80 item2
docker ps -a --filter name=item2
```

| Qual o erro? | Estado do container | Correção |
|---|---|---|
| | | |

---

## Item 3 — Porta trocada

A equipe quer abrir o site em `http://localhost:8080`.

```bash
docker run -d --name item3 -p 80:8080 nginx:alpine
curl http://localhost:8080
```

| Qual o erro? | O que o `curl` respondeu | Correção |
|---|---|---|
| | | |

---

## Item 4 — Containers que não se acham pelo nome

```bash
docker run -d --name servidor nginx:alpine
docker run --rm alpine wget -qO- http://servidor
```

| Qual o erro? | Mensagem que apareceu | Correção |
|---|---|---|
| | | |

---

## Item 5 — Volume não declarado

```yaml
services:
  banco:
    image: postgres:15-alpine
    environment:
      POSTGRES_PASSWORD: senha123
    volumes:
      - dados:/var/lib/postgresql/data
```

```bash
docker compose up -d
```

| Qual o erro? | Mensagem que apareceu | Correção |
|---|---|---|
| | | |

---

## Item 6 — Aplicação procurando o banco no lugar errado

```yaml
services:
  app:
    image: alpine
    command: sh -c "ping -c 3 localhost-banco || ping -c 3 $$DB_HOST"
    environment:
      DB_HOST: localhost
  banco:
    image: postgres:15-alpine
    environment:
      POSTGRES_PASSWORD: senha123
```

A equipe acha que o `app` está "conversando com o banco" porque o `ping` em `localhost` funciona.

```bash
docker compose up
```

| Qual o erro de raciocínio? | O que `localhost` significa dentro do `app`? | Correção |
|---|---|---|
| | | |

---

## Item 7 — YAML com indentação errada

```yaml
services:
  web:
  image: nginx:alpine
    ports:
      - "8080:80"
```

```bash
docker compose up -d
```

| Qual o erro? | Mensagem que apareceu | Correção |
|---|---|---|
| | | |

---

## Item 8 — Os dados sumiram

A equipe tem uma stack com banco e volume nomeado. Para "reiniciar tudo", rodou:

```bash
docker compose down -v
docker compose up -d
```

E reclamou que as tabelas sumiram.

| Qual o erro? | Comando certo para reiniciar sem perder dados |
|---|---|
| | |

---

## Limpeza

```bash
docker rm -f item2 item3 servidor
docker rmi item1 item2
cd ~/revisao/item5 && docker compose down -v
cd ~/revisao/item6 && docker compose down -v
cd ~/revisao/item7 && docker compose down
```

O gabarito com o resultado esperado de cada item está em `gabarito_atividade_revisao_erros.md`.
