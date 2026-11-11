# Atividade — Tags e registry privado

**Objetivo:** subir um registry privado no computador da equipe, enviar uma imagem para ele com tags de versão, consultar o catálogo e baixar a imagem de volta depois de apagá-la.

**Ambiente:** um computador Linux com Docker (com o plugin `docker compose`) e `curl` por equipe.
**Imagens usadas:** `registry:2` e `app-go:leve` (feita na atividade de multi-stage)

> Se aparecer `permission denied while trying to connect to the Docker daemon socket`, coloque `sudo` antes de cada comando `docker`.

Confira se a imagem da atividade anterior existe:

```bash
docker images app-go
```

**✅ Resultado esperado:** aparece `app-go` com a tag `leve`.
Se não aparecer, construa de novo na pasta `~/multistage`: `docker build -f Dockerfile.multistage -t app-go:leve .`

---

## Parte 1 — Entender o nome completo de uma imagem

```bash
docker pull alpine
docker images alpine
docker image inspect -f '{{.RepoDigests}}' alpine
```

**✅ Resultado esperado:** o `inspect` mostra `docker.io/library/alpine@sha256:...`. Ou seja, `alpine` é um apelido para `docker.io/library/alpine:latest`.

| Parte do nome | Valor no exemplo |
|---|---|
| registry | `docker.io` |
| namespace | `library` |
| repositório | `alpine` |
| tag | `latest` |

---

## Parte 2 — Subir o registry

```bash
mkdir -p ~/lab-registry && cd ~/lab-registry
```

Crie o `docker-compose.yml`:

```yaml
services:
  registry:
    image: registry:2
    ports:
      - "5000:5000"
    volumes:
      - dados_registry:/var/lib/registry

volumes:
  dados_registry:
```

```bash
docker compose up -d
curl -i http://localhost:5000/v2/
```

**✅ Resultado esperado:** `HTTP/1.1 200 OK` e corpo `{}`. O registry está no ar e vazio.

---

## Parte 3 — Taguear a imagem para o registry

```bash
docker tag app-go:leve localhost:5000/equipe/app-go:1.0.0
docker tag app-go:leve localhost:5000/equipe/app-go:latest
docker images | grep app-go
```

**✅ Resultado esperado:** três linhas (`app-go:leve`, `localhost:5000/equipe/app-go:1.0.0` e `:latest`) com o **mesmo IMAGE ID**. Uma tag é só mais um nome para a mesma imagem; nada foi copiado.

---

## Parte 4 — Enviar com `push`

```bash
docker push localhost:5000/equipe/app-go:1.0.0
docker push localhost:5000/equipe/app-go:latest
```

**✅ Resultado esperado:**
- No primeiro `push`, as camadas aparecem como `Pushed`.
- No segundo, aparecem como `Layer already exists`: as camadas já estavam lá e só a tag nova foi registrada.

---

## Parte 5 — Consultar o registry pela API

```bash
curl http://localhost:5000/v2/_catalog
curl http://localhost:5000/v2/equipe/app-go/tags/list
```

**✅ Resultado esperado:**

```text
{"repositories":["equipe/app-go"]}
{"name":"equipe/app-go","tags":["1.0.0","latest"]}
```

(a ordem das tags pode variar)

---

## Parte 6 — Apagar a imagem local e rodar direto do registry

```bash
docker rmi localhost:5000/equipe/app-go:1.0.0 localhost:5000/equipe/app-go:latest
docker images | grep localhost:5000
docker run -d --name teste-registry -p 8085:8080 localhost:5000/equipe/app-go:1.0.0
curl http://localhost:8085
```

**✅ Resultado esperado:**
- Depois do `rmi`, o `grep` não mostra nenhuma imagem `localhost:5000`.
- O `docker run` mostra `Unable to find image ... locally`, depois `Pulling from equipe/app-go`, e o container sobe.
- O `curl` responde `🚀 Servidor Go compilado com Multi-stage Build!`

---

## Parte 7 — Os dados do registry sobrevivem

```bash
docker compose down
docker compose up -d
curl http://localhost:5000/v2/_catalog
```

**✅ Resultado esperado:** `{"repositories":["equipe/app-go"]}`. As imagens ficaram guardadas no volume `dados_registry`.

---

## Parte 8 — Desafio (sem roteiro)

Publique no registry uma **nova versão** da aplicação:

1. Em `~/multistage/main.go`, troque o texto `Ambiente: Produção Segura (Non-root)` por `Ambiente: Versão 1.1.0`.
2. Construa a imagem, tagueie como `localhost:5000/equipe/app-go:1.1.0` **e** como `:latest`, e envie as duas.

**✅ Resultado esperado:**
- `curl http://localhost:5000/v2/equipe/app-go/tags/list` mostra `1.0.0`, `1.1.0` e `latest`.
- Um container de `:1.0.0` ainda responde o texto antigo; um de `:1.1.0` responde `Ambiente: Versão 1.1.0`.

---

## Entrega — responda em uma frase cada

1. Por que, na Parte 4, o segundo `push` não enviou nenhuma camada?
2. O que aconteceria com `docker push equipe/app-go:1.0.0` (sem `localhost:5000/`)?
3. Por que é mais seguro rodar em produção `app-go:1.0.0` do que `app-go:latest`?

---

## Limpeza

```bash
docker rm -f teste-registry
cd ~/lab-registry && docker compose down -v
```
