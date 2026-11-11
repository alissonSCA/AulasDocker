# Projeto Integrador — Aplicação em 3 camadas com Docker Compose

**Disciplina:** Docker e Administração de Sistemas
**Modalidade:** em equipes (até 3 alunos)
**Ambiente:** o computador Linux com Docker da equipe
**Data de entrega e apresentação:** definida pelo professor

---

## 1. O desafio

Cada equipe deve colocar no ar, com **um único comando** (`docker compose up -d --build`), uma aplicação com três serviços:

```text
navegador
   │  (única porta publicada)
   ▼
frontend (Nginx) ──rede-publica──▶ api (Dockerfile próprio) ──rede-privada──▶ banco (volume nomeado)
```

A aplicação pode ser simples (ex.: uma lista de tarefas, um cadastro de alunos, um contador de visitas). O que se avalia é a **infraestrutura Docker**, não a complexidade do código.

---

## 2. Requisitos

| # | Requisito |
|---|---|
| R1 | Serviço **frontend** com Nginx (site estático ou proxy reverso para a API), único serviço com porta publicada no computador. |
| R2 | Serviço **api** em Python, Node.js, Go ou PHP, construído por um **Dockerfile da equipe** via `build:` no Compose. |
| R3 | O Dockerfile da api usa **multi-stage** **ou** base Alpine com instruções ordenadas para aproveitar o cache. |
| R4 | A api roda com **usuário não-root** (`USER`). |
| R5 | Existe um `.dockerignore` que exclui pelo menos `.env` e `.git`. |
| R6 | Serviço **banco** (PostgreSQL, MariaDB/MySQL ou MongoDB) **sem porta publicada** no computador. |
| R7 | O banco grava seus dados em um **volume nomeado** declarado na seção `volumes:` do Compose. |
| R8 | O banco tem **healthcheck**, e a api usa `depends_on` com `condition: service_healthy`. |
| R9 | Duas redes: `rede-publica` (frontend + api) e `rede-privada` (api + banco). O frontend **não** está na `rede-privada`. |
| R10 | A api acessa o banco pelo **nome do serviço** (ex.: `banco`), nunca por IP ou `localhost`. |
| R11 | Senhas e nomes de banco ficam no `.env`; o repositório traz um `.env.example` e **não** traz o `.env`. |
| R12 | Um `README.md` explica a arquitetura e como executar. |

---

## 3. Como verificar cada requisito (e o resultado esperado)

A equipe deve rodar estes testes **antes** da apresentação. São os mesmos que o professor vai pedir.

| Requisito | Comando | ✅ Resultado esperado |
|---|---|---|
| Sobe com um comando | `docker compose up -d --build` | Termina sem erro. |
| R8 | `docker compose ps` | `banco` aparece `(healthy)`; `api` e `frontend` aparecem `Up`. |
| R1 | `curl http://localhost:<PORTA>` | Responde a página da aplicação. |
| R1, R6 | `docker compose ps` (coluna de portas) | Só o `frontend` mostra `0.0.0.0:<PORTA>->...`. |
| R2 | `docker images` | Aparece a imagem da api construída pela equipe. |
| R4 | `docker compose exec api id` | `uid` **diferente de 0**. |
| R9 | `docker network inspect <projeto>_rede-privada` | Lista `api` e `banco`; **não** lista `frontend`. |
| R9 | `docker compose exec frontend ping -c 1 banco` | Falha: `bad address 'banco'`. |
| R10 | `docker compose exec api ping -c 1 banco` | Funciona (ou o teste equivalente da linguagem, se a imagem não tiver `ping`). |
| R5, R11 | `docker compose exec api ls -la` | O `.env` **não** aparece dentro da imagem. |
| R7 | Gravar um dado pela aplicação → `docker compose down` → `docker compose up -d` | O dado continua lá. |
| R7 | `docker volume ls` | Aparece o volume nomeado do banco. |

---

## 4. Entregáveis

Pasta compactada ou repositório Git contendo:

```text
projeto/
├── docker-compose.yml
├── .env.example
├── README.md
├── frontend/          (arquivos do site e, se houver, nginx.conf)
└── api/
    ├── Dockerfile
    ├── .dockerignore
    └── código da aplicação
```

---

## 5. Apresentação

Cada equipe, no próprio computador:

1. Parte do zero: `docker compose down -v` e depois `docker compose up -d --build`.
2. Mostra a aplicação funcionando no navegador.
3. Executa os testes da seção 3 que o professor pedir.
4. Responde às perguntas técnicas do professor (critérios em `rubrica_avaliacao.md`).
