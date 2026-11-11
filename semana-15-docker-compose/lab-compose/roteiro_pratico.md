# Atividade — Docker Compose: do primeiro serviço à stack Web + PostgreSQL

**Objetivo:** subir serviços com um único arquivo `docker-compose.yml`, provar que o Compose cria uma rede onde os serviços se acham pelo nome e provar que um volume nomeado mantém os dados do banco quando a stack é derrubada.

**Ambiente:** um computador Linux com Docker (com o plugin `docker compose`) por equipe.
**Imagens usadas:** `nginx:alpine`, `postgres:15-alpine`

> Se aparecer `permission denied while trying to connect to the Docker daemon socket`, coloque `sudo` antes de cada comando `docker`.

Confira o Compose antes de começar:

```bash
docker compose version
```

**✅ Resultado esperado:** `Docker Compose version v2...` (ou superior). Se aparecer `docker: 'compose' is not a docker command`, avise o professor.

---

## Parte A — O primeiro Compose

```bash
mkdir -p ~/compose-1 && cd ~/compose-1
```

Crie o arquivo `docker-compose.yml` (indentação **só com espaços**, nunca com Tab):

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "8080:80"
```

Suba, confira e teste:

```bash
docker compose up -d
docker compose ps
curl -s http://localhost:8080 | grep title
docker network ls | grep compose-1
```

**✅ Resultado esperado:**
- `docker compose ps` mostra o container `compose-1-web-1` com estado `Up` (ou `running`) e a porta `0.0.0.0:8080->80/tcp`.
- O `curl` mostra `<title>Welcome to nginx!</title>`.
- Existe uma rede `compose-1_default`, criada automaticamente com o nome da pasta.

---

## Parte B — Dois serviços se achando pelo nome

Edite o `docker-compose.yml` e acrescente um segundo serviço:

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "8080:80"

  web2:
    image: nginx:alpine
    ports:
      - "8081:80"
```

```bash
docker compose up -d
docker compose ps
docker compose exec web2 wget -qO- http://web | grep title
```

**✅ Resultado esperado:**
- `docker compose ps` mostra **dois** containers: `compose-1-web-1` e `compose-1-web2-1`.
- O `wget` de dentro de `web2` mostra `<title>Welcome to nginx!</title>`: o nome do **serviço** (`web`) funciona como endereço, sem criar rede na mão.

Veja os logs e derrube tudo:

```bash
docker compose logs web
docker compose down
docker compose ps
docker network ls | grep compose-1
```

**✅ Resultado esperado:** os logs mostram as requisições `GET /` feitas pelo `curl` e pelo `wget`. Depois do `down`, o `ps` fica vazio e a rede `compose-1_default` some.

---

## Parte C — Stack Web + PostgreSQL com volume

```bash
mkdir -p ~/compose-2/html && cd ~/compose-2
echo '<h1>Stack da Equipe no ar</h1>' > html/index.html
```

Crie o `docker-compose.yml`:

```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "8080:80"
    volumes:
      - ./html:/usr/share/nginx/html:ro
    networks:
      - rede_interna

  banco:
    image: postgres:15-alpine
    environment:
      POSTGRES_USER: usuario_lab
      POSTGRES_PASSWORD: senha_lab_123
      POSTGRES_DB: sistema_academico
    volumes:
      - dados_postgres:/var/lib/postgresql/data
    networks:
      - rede_interna

volumes:
  dados_postgres:

networks:
  rede_interna:
```

### C1 — Subir e conferir

```bash
docker compose up -d
docker compose ps
docker volume ls | grep dados_postgres
curl http://localhost:8080
```

**✅ Resultado esperado:**
- Dois containers rodando: `compose-2-web-1` e `compose-2-banco-1`.
- Existe o volume `compose-2_dados_postgres`.
- O `curl` mostra `<h1>Stack da Equipe no ar</h1>`.

### C2 — Bind mount: editar o site sem recriar o container

```bash
echo '<h1>Site alterado ao vivo</h1>' > html/index.html
curl http://localhost:8080
```

**✅ Resultado esperado:** `<h1>Site alterado ao vivo</h1>`, sem rodar nenhum comando do Docker.

### C3 — Gravar dados no banco

Aguarde uns 5 segundos após o `up` (o PostgreSQL precisa inicializar) e rode:

```bash
docker compose exec banco psql -U usuario_lab -d sistema_academico \
  -c "CREATE TABLE alunos (id SERIAL PRIMARY KEY, nome VARCHAR(100));"

docker compose exec banco psql -U usuario_lab -d sistema_academico \
  -c "INSERT INTO alunos (nome) VALUES ('Aluno da Equipe');"

docker compose exec banco psql -U usuario_lab -d sistema_academico \
  -c "SELECT * FROM alunos;"
```

**✅ Resultado esperado:** `CREATE TABLE`, depois `INSERT 0 1`, depois:

```text
 id |      nome
----+-----------------
  1 | Aluno da Equipe
(1 row)
```

> Se aparecer `the database system is starting up`, espere alguns segundos e repita.

### C4 — `down` sem `-v`: os dados ficam

```bash
docker compose down
docker volume ls | grep dados_postgres
docker compose up -d
sleep 5
docker compose exec banco psql -U usuario_lab -d sistema_academico -c "SELECT * FROM alunos;"
```

**✅ Resultado esperado:** o volume continua listado depois do `down`, e o `SELECT` mostra **de novo** a linha `1 | Aluno da Equipe`. Os containers foram apagados, mas os dados estavam no volume.

### C5 — `down -v`: os dados somem

```bash
docker compose down -v
docker volume ls | grep dados_postgres
docker compose up -d
sleep 5
docker compose exec banco psql -U usuario_lab -d sistema_academico -c "SELECT * FROM alunos;"
```

**✅ Resultado esperado:** o `grep` não mostra nada (volume apagado) e o `SELECT` responde `ERROR:  relation "alunos" does not exist`. O banco começou do zero.

---

## Entrega — mostre ao professor

1. A Parte C4 funcionando (dado sobrevivendo ao `down`).
2. Responda em uma frase cada:
   - Qual a diferença entre `docker compose down` e `docker compose down -v`?
   - No `wget` da Parte B, por que o endereço foi `http://web` e não `http://localhost:8080`?
   - Na Parte C, qual serviço usa **bind mount** e qual usa **volume nomeado**?

---

## Limpeza

```bash
cd ~/compose-2 && docker compose down -v
cd ~/compose-1 && docker compose down
```
