# Atividade — Otimizando um Dockerfile (camadas, cache e `.dockerignore`)

**Objetivo:** construir uma imagem com um Dockerfile mal escrito, medir os problemas e corrigi-los com três boas práticas: juntar `RUN`, ordenar as instruções para aproveitar o cache e usar `.dockerignore`.

**Ambiente:** um computador Linux com Docker por equipe.
**Imagens usadas:** `ubuntu:22.04`

> Se aparecer `permission denied while trying to connect to the Docker daemon socket`, coloque `sudo` antes de cada comando `docker`.

---

## Parte 1 — Preparar a pasta do projeto

```bash
mkdir -p ~/atividade-build && cd ~/atividade-build
echo '<h1>Site da Equipe - versao 1</h1>' > index.html
echo 'SENHA_BANCO=segredo123' > .env
dd if=/dev/zero of=backup.iso bs=1M count=100
ls -lh
```

**✅ Resultado esperado:** a pasta tem `index.html`, `.env` (use `ls -la` para vê-lo) e `backup.iso` com **100M**.

---

## Parte 2 — Construir a versão "ruim"

Crie o arquivo `Dockerfile.ruim` com o conteúdo abaixo (use o `nano`):

```dockerfile
FROM ubuntu:22.04
COPY . /var/www/html/
RUN apt-get update
RUN apt-get install -y nginx
RUN apt-get install -y curl
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

Construa e meça:

```bash
docker build -f Dockerfile.ruim -t site:ruim .
docker images site
docker history site:ruim
```

**✅ Resultado esperado:**
- `docker images site` mostra `site:ruim` com **cerca de 300 MB** (o número exato varia).
- `docker history site:ruim` mostra uma camada `COPY . /var/www/html/` com **mais de 100 MB** (o `backup.iso` entrou na imagem) e uma camada `RUN apt-get update` com dezenas de MB (listas de pacotes que ninguém vai usar).

---

## Parte 3 — Provar que um segredo vazou para a imagem

```bash
docker run --rm site:ruim cat /var/www/html/.env
```

**✅ Resultado esperado:** aparece `SENHA_BANCO=segredo123`. Quem baixar essa imagem lê a senha.

---

## Parte 4 — Provar que a ordem das instruções quebra o cache

Altere o site e reconstrua, medindo o tempo:

```bash
echo '<h1>Site da Equipe - versao 2</h1>' > index.html
time docker build -f Dockerfile.ruim -t site:ruim .
```

**✅ Resultado esperado:** nenhum passo `RUN apt-get ...` aparece como `CACHED`; o `apt-get` roda de novo e o build demora tanto quanto o primeiro. Isso acontece porque o `COPY` vem **antes** dos `RUN`: mudou um arquivo, todas as camadas seguintes são refeitas.

---

## Parte 5 — Construir a versão otimizada

Crie o arquivo `.dockerignore`:

```text
.env
*.iso
Dockerfile*
.dockerignore
```

Crie o arquivo `Dockerfile.bom`:

```dockerfile
FROM ubuntu:22.04
RUN apt-get update \
 && apt-get install -y --no-install-recommends nginx curl \
 && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

Construa e compare:

```bash
docker build -f Dockerfile.bom -t site:bom .
docker images site
docker history site:bom
docker run --rm site:bom ls -la /var/www/html/
```

**✅ Resultado esperado:**
- `site:bom` fica **pelo menos 100 MB menor** que `site:ruim`.
- No `docker history site:bom` há **um único** `RUN` para os pacotes e o `COPY` tem poucos bytes.
- O `ls` mostra o `index.html`, mas **não** mostra `.env` nem `backup.iso`.

---

## Parte 6 — Provar que agora o cache funciona

```bash
echo '<h1>Site da Equipe - versao 3</h1>' > index.html
time docker build -f Dockerfile.bom -t site:bom .
```

**✅ Resultado esperado:** o passo `RUN apt-get update && ...` aparece como **`CACHED`** e o build termina em poucos segundos. Só a camada do `COPY` foi refeita.

---

## Parte 7 — Testar o site

```bash
docker run -d --name site-bom -p 8080:80 site:bom
curl http://localhost:8080
```

**✅ Resultado esperado:** `<h1>Site da Equipe - versao 3</h1>`

---

## Entrega — mostre ao professor

| Item | Valor da equipe |
|---|---|
| Tamanho de `site:ruim` | ________ MB |
| Tamanho de `site:bom` | ________ MB |
| Diferença | ________ MB |
| O `.env` aparece em `site:bom`? (sim/não) | ________ |
| O `RUN` ficou `CACHED` na Parte 6? (sim/não) | ________ |

E responda em uma frase cada:
1. Por que o `backup.iso` deixou a imagem maior mesmo sem ser usado pelo site?
2. Por que o `COPY` deve vir depois da instalação de pacotes?

---

## Limpeza

```bash
docker rm -f site-bom
docker rmi site:ruim site:bom
```
