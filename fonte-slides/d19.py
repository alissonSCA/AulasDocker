from gen import Deck

FILE = "Slides_Semana_19_Troubleshooting_Projeto"
N = "Projeto"

def build():
    d = Deck("Mãos no projeto", "Docker & Linux — Projeto Integrador")
    d.cover("Técnico em Informática · Docker & Linux", "Mãos no projeto", "Mentoria, tira-dúvidas e banca do Projeto Integrador",
            ["$ docker compose up -d --build", "✔ Container projeto-banco-1     Healthy",
             "✔ Container projeto-api-1       Started", "✔ Container projeto-frontend-1  Started"])
    d.bullets("Roteiro", "O que vamos fazer", [
        "Kahoot 03: multi-stage, segurança e registries", "**Atividade:** sprint do projeto com a checagem de cada requisito",
        "Tira-dúvidas aberto pré-AP3", "Banca de apresentação dos projetos", "Devolutiva e orientações para a AP3"], hl=(1, 3))
    d.quote("K", "Kahoot 03", "20 questões sobre multi-stage, usuário não-root, tags e registries.",
            "Arquivo: kahoot-distribuicao-e-seguranca.md (na pasta de registries)")
    d.twocode("Ponto de partida", "Esqueleto do `docker-compose.yml` do projeto",
              ("docker-compose.yml (parte 1)", ["services:", "  frontend:", "    image: nginx:1.27-alpine", "    ports:", "      - \"8080:80\"",
                "    networks: [rede-publica]", "  api:", "    build: ./api", "    env_file: .env", "    depends_on:", "      banco:",
                "        condition: service_healthy", "    networks: [rede-publica, rede-privada]"], "file"),
              ("docker-compose.yml (parte 2)", ["  banco:", "    image: postgres:15-alpine", "    env_file: .env", "    volumes:",
                "      - dados:/var/lib/postgresql/data", "    healthcheck:", "      test: [\"CMD-SHELL\", \"pg_isready -U $${POSTGRES_USER}\"]",
                "      interval: 5s", "      retries: 5", "    networks: [rede-privada]", "volumes:", "  dados:", "networks:",
                "  rede-publica:", "  rede-privada:"], "file"), size=10.5)
    d.cards("Lendo o esqueleto", "Onde está cada exigência da rubrica",
            [("Isolamento", "O banco está só na `rede-privada`. O frontend nunca o enxerga."),
             ("Persistência", "Volume nomeado `dados` declarado na raiz do arquivo."),
             ("Ordem", "A api só sobe com o banco `healthy`.")], dark=True)
    d.code("Backend", "Exemplo de Dockerfile de API em Python",
           ["FROM python:3.12-alpine", "RUN addgroup -S app && adduser -S app -G app", "WORKDIR /app", "COPY requirements.txt .",
            "RUN pip install --no-cache-dir -r requirements.txt", "COPY . .", "USER app", "EXPOSE 5000", "CMD [\"python\", \"app.py\"]"],
           side=["Base Alpine com tag fixa", "Dependências antes do código: cache", "`--no-cache-dir`: sem lixo do pip na camada",
                 "Não esqueça o `.dockerignore` (`.env`, `__pycache__`, `.git`)"],
           btitle="projeto/api/Dockerfile", kind="file")

    # ---------- SPRINT ----------
    d.section("Prática", "Sprint do projeto", "O professor circula entre as equipes. Objetivo: todo mundo sai com a stack subindo.",
              ["Atividade", "Mentoria"])
    d.table("Atividade · Projeto", "Teste cada requisito — parte 1", ["Teste", "Comando", "✅ Resultado esperado"], [
        ["Sobe com um comando", "`docker compose up -d --build`", "Termina sem erro"],
        ["Banco saudável e ordem", "`docker compose ps`", "`banco` `(healthy)`; `api` e `frontend` `Up`"],
        ["Aplicação no ar", "`curl http://localhost:<PORTA>`", "Responde a página da aplicação"],
        ["Só o frontend exposto", "`docker compose ps` (coluna PORTS)", "Só o `frontend` com `0.0.0.0:...`"],
        ["API não-root", "`docker compose exec api id`", "`uid` diferente de 0"],
        ["Imagem própria", "`docker images`", "Aparece a imagem da api"]], size=13, widths=[24, 38, 38])
    d.table("Atividade · Projeto", "Teste cada requisito — parte 2", ["Teste", "Comando", "✅ Resultado esperado"], [
        ["Banco isolado", "`docker network inspect <projeto>_rede-privada`", "Lista `api` e `banco`; **não** lista `frontend`"],
        ["Frontend não vê o banco", "`docker compose exec frontend ping -c 1 banco`", "`bad address 'banco'`"],
        ["API acha o banco pelo nome", "`docker compose exec api ping -c 1 banco`", "Funciona (ou teste equivalente da linguagem)"],
        ["Segredo fora da imagem", "`docker compose exec api ls -la`", "O `.env` **não** aparece"],
        ["Persistência", "gravar dado → `down` → `up -d`", "O dado continua lá"],
        ["Volume nomeado", "`docker volume ls`", "Aparece o volume do banco"]], size=13, widths=[24, 42, 34])
    d.table("Travou?", "Os problemas mais comuns em projetos", ["Sintoma", "Causa provável", "Correção"], [
        ["API não conecta no banco", "Usando `localhost` em vez do nome do serviço", "`DB_HOST=banco`"],
        ["API sobe antes do banco e cai", "Faltou `condition: service_healthy`", "`healthcheck` + `depends_on`"],
        ["Mudei o código e nada mudou", "Imagem antiga", "`up -d --build`"],
        ["Senha nova não funciona", "Volume criado com a senha antiga", "`down -v` (apaga os dados!) e subir de novo"],
        ["`permission denied` na API", "`USER` sem permissão na pasta", "`chown` antes do `USER`"]], size=13, widths=[30, 36, 34])
    d.bullets("Tira-dúvidas pré-AP3", "A AP3 cobre a disciplina inteira", [
        "Linux e SSH: navegação, permissões, conexão `ssh usuario@ip -p porta`",
        "Ciclo de vida: `run`, `stop`, `start`, `rm`, `exec`, `logs`", "Volumes, Dockerfile, Redes e Compose (tudo da AP2)",
        "Multi-stage, `USER`, tags, registry e códigos de saída", "Tragam a dúvida — se uma pessoa tem, outras dez também têm"],
        intro="Assuntos que valem revisão:", hl=(4,))
    d.cards("Checkpoint", "Como a equipe sai daqui hoje",
            [("Verde", "Todos os testes passam. Falta só ensaiar a apresentação."),
             ("Amarelo", "Sobe, mas algum teste falha. Terminar antes da banca."),
             ("Vermelho", "Não sobe. Combinar com o professor um atendimento antes da banca.")], dark=True)

    # ---------- BANCA ----------
    d.section("Banca", "Apresentação dos projetos", "Cada equipe mostra a stack no ar e responde perguntas técnicas.", ["Avaliação", "Em equipe"])
    d.table("Roteiro da apresentação", "O que cada equipe mostra, nesta ordem", ["#", "O que mostrar", "✅ O professor espera ver"], [
        ["1", "Tema e desenho da arquitetura (README)", "3 serviços, 2 redes, 1 volume, 1 porta"],
        ["2", "`docker compose down -v` e `up -d --build` do zero", "Banco `(healthy)` e tudo `Up`"],
        ["3", "A aplicação funcionando no navegador, gravando no banco", "Dado novo aparece na tela"],
        ["4", "`down` + `up -d`", "O dado continua lá"], ["5", "Perguntas do professor", "Respostas com o porquê"]],
        widths=[6, 50, 44], note="O tempo por equipe é definido pelo professor conforme o tamanho da turma.")
    d.bullets("Perguntas da banca", "Prepare-se para responder", [
        "Por que o banco não tem `ports`? Como a API chega nele?", "O que acontece se eu rodar `docker compose down -v`?",
        "Mostre que a API não roda como root", "Por que esta ordem de instruções no Dockerfile?",
        "O que tem no seu `.dockerignore` e por quê?"])
    d.table("Critérios", "Lembrete da rubrica", ["Critério", "Peso", "Como provar na banca"], [
        ["Dockerfile e otimização", "2,0", "`docker images` e `docker history`"], ["Segurança", "1,5", "`docker compose exec api id`"],
        ["Redes e isolamento", "2,0", "`docker network inspect` nas duas redes"], ["Persistência", "1,5", "`down` + `up -d` com dados"],
        ["Compose e `.env`", "1,5", "`docker compose config` e `.env.example`"], ["Demonstração e domínio", "1,5", "Respostas da banca"]],
        widths=[34, 10, 56])
    d.quote("★", "Banca", "Vocês saíram do primeiro ls para uma aplicação de três camadas. Mostrem isso com orgulho.",
            "Ordem das equipes no quadro.")
    d.bullets("Devolutiva", "O que vimos nas apresentações", [
        "Pontos fortes que apareceram em várias equipes", "Erros que se repetiram — e como evitar",
        "Ideias de evolução: CI/CD, Kubernetes, nuvem", "Esses pontos também caem na AP3"],
        intro="Preenchido ao vivo pelo professor ao final da banca.")
    d.cards("A seguir", "AP3 — Prova Final",
            [("Conteúdo", "A disciplina inteira, de Linux/SSH a Troubleshooting"),
             ("Formato", "Individual, sem consulta, 10 questões, versões A e B"),
             ("Como estudar", "Slides, roteiros das atividades, gabaritos dos Kahoots e da AP2")], dark=True)
    d.end("Dúvidas?", "Parabéns pelos projetos. Nos vemos na AP3.",
          ["Revisem o `guia_troubleshooting.md`", "Tragam caneta azul ou preta"])
    return d
