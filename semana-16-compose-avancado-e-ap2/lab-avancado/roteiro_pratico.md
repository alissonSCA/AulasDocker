# Atividade — Compose avançado: `.env`, `healthcheck`, `depends_on` e `build:`

**Objetivo:** subir uma stack com três serviços em que (1) as senhas ficam fora do `docker-compose.yml`, num arquivo `.env`; (2) o banco informa quando está pronto (`healthcheck`); (3) os outros serviços só iniciam depois disso (`depends_on`); e (4) a imagem do site é construída pelo próprio Compose (`build:`).

**Ambiente:** um computador Linux com Docker (com o plugin `docker compose`) por equipe.
**Imagens usadas:** `nginx:alpine`, `postgres:15-alpine`, `adminer:4.8.1`

> Se aparecer `permission denied while trying to connect to the Docker daemon socket`, coloque `sudo` antes de cada comando `docker`.

---

## Parte 1 — Montar a pasta

Copie a pasta `lab-avancado/` do repositório da disciplina para `~/lab-avancado` **ou** crie os arquivos abaixo.

```bash
mkdir -p ~/lab-avancado/site && cd ~/lab-avancado
```

`site/Dockerfile`:

```dockerfile
FROM nginx:alpine
COPY index.html /usr/share/nginx/html/index.html
```

`site/index.html`:

```html
<h1>Site da Equipe - v1</h1>
```

`.env.example`:

```text
PORTA_SITE=8080
PORTA_ADMINER=8081
DB_USER=admin_sistema
DB_PASSWORD=senha_super_secreta_987
DB_NAME=banco_academico
```

`docker-compose.yml`:

```yaml
services:
  site:
    build: ./site
    image: site-equipe:v1
    ports:
      - "${PORTA_SITE:-8080}:80"
    depends_on:
      banco:
        condition: service_healthy
    networks:
      - rede-app

  adminer:
    image: adminer:4.8.1
    ports:
      - "${PORTA_ADMINER:-8081}:8080"
    depends_on:
      banco:
        condition: service_healthy
    networks:
      - rede-app

  banco:
    image: postgres:15-alpine
    environment:
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASSWORD}
      POSTGRES_DB: ${DB_NAME}
    volumes:
      - dados-banco:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}"]
      interval: 5s
      timeout: 5s
      retries: 10
    networks:
      - rede-app

volumes:
  dados-banco:

networks:
  rede-app:
```

```bash
ls -la
```

**✅ Resultado esperado:** existem `docker-compose.yml`, `.env.example` e a pasta `site/`. Ainda **não** existe `.env`.

---

## Parte 2 — O que acontece sem o `.env`

```bash
docker compose up -d
```

**✅ Resultado esperado:**
- Avisos `The "DB_USER" variable is not set. Defaulting to a blank string.` (o mesmo para `DB_PASSWORD` e `DB_NAME`).
- O banco não sobe e o Compose termina com um erro parecido com `dependency failed to start: container lab-avancado-banco-1 exited (1)`.

Confirme o motivo:

```bash
docker compose logs banco
```

**✅ Resultado esperado:** `Database is uninitialized and superuser password is not specified.` Sem senha, o PostgreSQL se recusa a iniciar. E repare: `site` e `adminer` **nem foram iniciados**, porque dependem do banco saudável.

```bash
docker compose down -v
```

---

## Parte 3 — Criar o `.env` e conferir a substituição

```bash
cp .env.example .env
docker compose config | grep -A3 "POSTGRES_"
```

**✅ Resultado esperado:** o `config` mostra o arquivo final com os valores reais no lugar das variáveis, por exemplo `POSTGRES_USER: admin_sistema`. Nenhum aviso de variável vazia.

---

## Parte 4 — Subir e acompanhar o `healthcheck`

```bash
docker compose up -d --build
docker compose ps
```

Repita o `docker compose ps` a cada poucos segundos.

**✅ Resultado esperado:**
- No começo, o banco aparece com `(health: starting)`.
- Depois de alguns segundos ele passa a `(healthy)`, e só então `site` e `adminer` aparecem como `Up`.
- `docker images site-equipe` mostra a imagem `site-equipe:v1`, construída pelo Compose.

---

## Parte 5 — Testar o site e o acesso ao banco pelo nome do serviço

```bash
curl http://localhost:8080
```

**✅ Resultado esperado:** `<h1>Site da Equipe - v1</h1>`

Abra `http://localhost:8081` no navegador (Adminer) e preencha:

| Campo | Valor |
|---|---|
| Sistema | PostgreSQL |
| Servidor | `banco` |
| Usuário | valor de `DB_USER` no `.env` |
| Senha | valor de `DB_PASSWORD` no `.env` |
| Base de dados | valor de `DB_NAME` no `.env` |

**✅ Resultado esperado:** o Adminer entra no banco `banco_academico`. O endereço do servidor foi só o **nome do serviço**, `banco`.

Agora tente acessar o banco direto do computador:

```bash
docker compose port banco 5432
```

**✅ Resultado esperado:** nenhuma porta aparece (ou um erro dizendo que não há porta publicada). O banco só é acessível de dentro da rede `rede-app`.

---

## Parte 6 — Mudar configuração sem editar o `docker-compose.yml`

Edite o `.env` e troque `PORTA_SITE=8080` por `PORTA_SITE=9090`.

```bash
docker compose up -d
docker compose ps site
curl http://localhost:9090
```

**✅ Resultado esperado:** o Compose recria **só** o serviço `site`; a porta agora é `0.0.0.0:9090->80/tcp` e o `curl` na 9090 mostra o site.

---

## Parte 7 — Reconstruir a imagem com `build:`

Edite `site/index.html` e troque `v1` por `v2`.

```bash
docker compose up -d
curl http://localhost:9090
docker compose up -d --build
curl http://localhost:9090
```

**✅ Resultado esperado:** o primeiro `curl` ainda mostra **v1** (sem `--build`, o Compose reaproveita a imagem que já existe). Depois do `--build`, o segundo `curl` mostra **v2**.

---

## Entrega — mostre ao professor

1. `docker compose ps` com o banco `(healthy)` e os outros serviços `Up`.
2. O Adminer conectado usando o servidor `banco`.
3. Responda em uma frase cada:
   - Por que o arquivo `.env` não deve ser enviado para o Git, mas o `.env.example` sim?
   - O que garante `condition: service_healthy` que um `depends_on` simples não garante?
   - Por que foi preciso `--build` na Parte 7?

---

## Limpeza

```bash
docker compose down -v
docker rmi site-equipe:v1
```
