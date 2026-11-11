from gen import Deck

FILE = "Slides_Semana_16_Compose_Avancado_AP2"
N = "Compose avançado"
NR = "Revisão"

def build():
    d = Deck("Compose avançado", "Docker & Linux — Compose Avançado e Revisão")
    d.cover("Técnico em Informática · Docker & Linux", "Compose avançado",
            "Senhas fora do código, serviços que esperam uns pelos outros — e revisão para a AP2",
            ["$ docker compose ps", "NAME                     STATUS", "lab-avancado-site-1      Up 10s",
             "lab-avancado-banco-1     Up 16s (healthy)", "# o que significa esse (healthy)?"])
    d.bullets("Roteiro", "O que vamos fazer", [
        "Arquivo `.env`: tirando senhas do `docker-compose.yml`",
        "`depends_on` e `healthcheck`: subir não é estar pronto",
        "`build:` — o Compose construindo a sua própria imagem",
        "**Atividade:** stack com `.env`, `healthcheck`, `depends_on` e `build:`",
        "**Revisão:** Kahoot, caça aos erros e tira-dúvidas para a AP2"], hl=(3, 4))
    d.code("Problema 1", "A senha está no arquivo que vai para o Git",
           ["banco:", "  image: postgres:15-alpine", "  environment:", "    POSTGRES_USER: usuario_lab",
            "    POSTGRES_PASSWORD: senha_lab_123   # 😬", "    POSTGRES_DB: sistema_academico"],
           side=["Qualquer pessoa com acesso ao repositório vê a senha", "Trocar a senha = editar o arquivo da aplicação",
                 "Senha de desenvolvimento e de produção deveriam ser diferentes"], btitle="docker-compose.yml", kind="file")
    d.twocode("Solução", "O arquivo `.env` guarda os valores",
              (".env  (NÃO vai para o Git)", ["DB_USER=admin_sistema", "DB_PASSWORD=troque-esta-senha", "DB_NAME=banco_academico",
                                              "PORTA_SITE=8080"], "file"),
              ("docker-compose.yml", ["banco:", "  image: postgres:15-alpine", "  environment:", "    POSTGRES_USER: ${DB_USER}",
                                      "    POSTGRES_PASSWORD: ${DB_PASSWORD}", "    POSTGRES_DB: ${DB_NAME}"], "file"),
              note="O Compose lê o .env da mesma pasta automaticamente e troca cada ${VAR} pelo valor.", dark=True)
    d.bullets("Boas práticas com .env", "`.env` e `.env.example` andam juntos", [
        "`.env` → valores reais, fica fora do Git (coloque no `.gitignore`)",
        "`.env.example` → mesmo formato, valores de exemplo, vai para o Git",
        "Quem clona o projeto: `cp .env.example .env` e ajusta",
        "`${PORTA_SITE:-8080}` → usa 8080 se a variável não existir",
        "Confira o resultado final com `docker compose config`"])
    d.code("Conferindo", "`docker compose config` mostra o arquivo já resolvido",
           ["$ docker compose config", "services:", "  banco:", "    environment:", "      POSTGRES_DB: banco_academico",
            "      POSTGRES_PASSWORD: troque-esta-senha", "      POSTGRES_USER: admin_sistema",
            "# se aparecer vazio, a variável não foi encontrada no .env"],
           side=["Mostra exatamente o que o Compose vai usar", "Erro de YAML aparece aqui antes de subir",
                 "Bom hábito antes de todo `up -d`"])
    d.quiz("O banco está “Up”. A aplicação já pode conectar?",
           "O container do PostgreSQL acabou de iniciar e aparece como `Up` no `docker compose ps`.",
           "Sim, Up quer dizer pronto", "Não necessariamente")
    d.cards("Resposta: B", "Subir não é estar pronto",
            [("0 s", "Container criado, processo iniciou → `Up`"), ("1–5 s", "Banco inicializando: conexões são recusadas"),
             ("~5 s", "`ready to accept connections` → agora sim")],
            intro="“Up” só diz que o processo começou. O PostgreSQL ainda leva alguns segundos antes de aceitar conexões.",
            note="Se a aplicação tenta conectar no segundo 1, ela falha e cai. É isso que o healthcheck resolve.", hl=2)
    d.code("Healthcheck", "Ensinando o Docker a perguntar “você está bem?”",
           ["banco:", "  image: postgres:15-alpine", "  healthcheck:",
            "    test: [\"CMD-SHELL\", \"pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}\"]",
            "    interval: 5s    # pergunta a cada 5 s", "    timeout: 5s     # espera a resposta por 5 s",
            "    retries: 10     # 10 falhas seguidas = unhealthy"],
           side=["`test` é um comando rodado dentro do container", "Saída 0 = saudável; qualquer outra = falhou",
                 "`$$` = a variável é lida dentro do container", "Estados: `starting` → `healthy` ou `unhealthy`"],
           btitle="docker-compose.yml", kind="file", dark=True, size=12)
    d.code("depends_on", "O serviço só sobe com o banco saudável",
           ["site:", "  build: ./site", "  depends_on:", "    banco:", "      condition: service_healthy"],
           side=["`depends_on` define a ordem de subida", "Sozinho, **não** espera o banco ficar pronto",
                 "Com `service_healthy`, espera de verdade", "Exige um `healthcheck` no banco"], btitle="docker-compose.yml", kind="file")
    d.code("build:", "O Compose também constrói a sua imagem",
           ["site:", "  build: ./site          # pasta com o Dockerfile", "  image: site-equipe:v1  # nome da imagem gerada",
            "  ports:", "    - \"${PORTA_SITE:-8080}:80\""],
           side=["Junta Dockerfile e Compose num comando só", "`docker compose up -d --build` reconstrói antes de subir",
                 "Mudou o código? **Sem** `--build`, o Compose usa a imagem antiga"], btitle="docker-compose.yml", kind="file", dark=True)

    # ---------- ATIVIDADE ----------
    d.section("Prática", "Compose avançado", "Uma stack com site, Adminer e PostgreSQL usando os 4 recursos.", ["Atividade", "Em equipe"])
    d.activity(N, "Site + Adminer + PostgreSQL",
               "Cada passo prova um recurso. Os arquivos estão na pasta `lab-avancado/` do repositório.",
               ["Subir **sem** `.env` e ver o banco recusar", "Criar o `.env` e conferir com `config`",
                "Acompanhar o banco ficar `(healthy)` antes dos outros", "Entrar no banco pelo Adminer usando o nome `banco`",
                "Mudar a porta só no `.env`", "Reconstruir a imagem do site com `--build`"],
               [("Imagens", "`nginx:alpine`, `postgres:15-alpine`, `adminer:4.8.1`"),
                ("Pasta", "Copie `lab-avancado/` para `~/lab-avancado`"), ("Roteiro completo", "`lab-avancado/roteiro_pratico.md`"),
                ("Permission denied?", "Use `sudo` antes de `docker`.")])
    d.twocode("Atividade · Compose avançado", "O arquivo da stack",
              ("docker-compose.yml (parte 1)", ["services:", "  site:", "    build: ./site", "    image: site-equipe:v1", "    ports:",
                "      - \"${PORTA_SITE:-8080}:80\"", "    depends_on:", "      banco:", "        condition: service_healthy",
                "  adminer:", "    image: adminer:4.8.1", "    ports:", "      - \"${PORTA_ADMINER:-8081}:8080\"",
                "    depends_on:", "      banco:", "        condition: service_healthy"], "file"),
              ("docker-compose.yml (parte 2)", ["  banco:", "    image: postgres:15-alpine", "    environment:",
                "      POSTGRES_USER: ${DB_USER}", "      POSTGRES_PASSWORD: ${DB_PASSWORD}", "      POSTGRES_DB: ${DB_NAME}",
                "    volumes:", "      - dados-banco:/var/lib/postgresql/data", "    healthcheck:",
                "      test: [\"CMD-SHELL\",", "        \"pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}\"]", "      interval: 5s", "      retries: 10",
                "volumes:", "  dados-banco:"], "file"), size=10.5)
    d.steps(N, "Sem `.env` e com `.env`", [
        ("Na pasta, suba **sem** criar o `.env`", ["$ cd ~/lab-avancado", "$ docker compose up -d"],
         "Avisos `The \"DB_USER\" variable is not set` e erro `dependency failed to start: ... banco-1 exited (1)`."),
        ("Descubra o motivo", ["$ docker compose logs banco", "$ docker compose down -v"],
         "`superuser password is not specified`. `site` e `adminer` **nem iniciaram**."),
        ("Crie o `.env` e confira a substituição", ["$ cp .env.example .env", "$ docker compose config | grep POSTGRES_"],
         "Valores reais, ex.: `POSTGRES_USER: admin_sistema`. Nenhum aviso de variável vazia."),
    ])
    d.steps(N, "Healthcheck e acesso pelo nome do serviço", [
        ("Suba e repita o `ps` a cada poucos segundos", ["$ docker compose up -d --build", "$ docker compose ps"],
         "Banco `(health: starting)` → `(healthy)`; só então `site` e `adminer` ficam `Up`."),
        ("Teste o site", ["$ curl http://localhost:8080"], "`<h1>Site da Equipe - v1</h1>`"),
        ("Abra `http://localhost:8081` no navegador: Sistema **PostgreSQL**, Servidor **banco**, usuário, senha e base do `.env`",
         None, "O Adminer entra em `banco_academico`. O endereço foi só o **nome do serviço**."),
    ], start=4)
    d.steps(N, "Mudar configuração e reconstruir", [
        ("No `.env`, troque `PORTA_SITE=8080` por `9090` e aplique", ["$ docker compose up -d", "$ curl http://localhost:9090"],
         "O Compose recria **só** o `site`; agora na porta 9090."),
        ("Em `site/index.html`, troque `v1` por `v2` e suba **sem** `--build`", ["$ docker compose up -d", "$ curl http://localhost:9090"],
         "Ainda mostra **v1**: o Compose reaproveitou a imagem existente."),
        ("Agora **com** `--build`", ["$ docker compose up -d --build", "$ curl http://localhost:9090"], "Mostra **v2**."),
        ("Limpe", ["$ docker compose down -v && docker rmi site-equipe:v1"], "`docker compose ps` vazio."),
    ], start=7)
    d.table("Resumo", "Os 4 recursos de hoje", ["Recurso", "Problema que resolve", "Onde fica"], [
        ["`.env`", "Senhas e configurações dentro do código", "Arquivo `.env` + `${VAR}` no YAML"],
        ["`healthcheck`", "“Up” não significa “pronto”", "No serviço que precisa ser testado"],
        ["`depends_on` + `condition`", "Ordem e espera entre serviços", "No serviço que depende"],
        ["`build:`", "Usar a própria imagem na stack", "No serviço da aplicação"]], widths=[24, 40, 36])

    # ---------- REVISÃO ----------
    d.section("Revisão", "Revisão + tira-dúvidas", "Chegar seguro na AP2: Volumes, Dockerfile, Redes e Compose.",
              ["Kahoot", "Atividade", "Tira-dúvidas"])
    d.table("O que cai na AP2", "Mapa do conteúdo", ["Bloco", "Você precisa saber"], [
        ["Volumes", "Camada gravável, bind mount × named volume, `rm -v`, `down -v`"],
        ["Dockerfile", "Instruções, camadas, cache, `docker build`, `.dockerignore`"],
        ["Redes", "Drivers, bridge padrão × customizada, DNS pelo nome, isolamento"],
        ["Compose", "Estrutura do YAML, `up`/`down`, volumes, `.env`, `depends_on`, `healthcheck`"]], widths=[20, 80])
    d.quote("K", "Kahoot de revisão", "25 questões misturando Volumes, Dockerfile, Redes e Compose.",
            "Arquivo: kahoot-revisao-ap2.md · a cada 5 perguntas, paramos para comentar a que teve mais erros.")
    d.code("Caça aos erros · 1", "Este Dockerfile tem 4 problemas. Quais?",
           ["FROM ubuntu", "RUN apt-get update", "RUN apt-get install -y nginx", "COPY . /var/www/html", "EXPOSE 80", "CMD nginx"],
           side=["Discuta em dupla antes de ver o próximo slide", "Pense em: tag, camadas, cache, contexto e processo em primeiro plano"],
           btitle="Dockerfile", kind="file")
    d.code("Gabarito · 1", "Os 4 problemas, corrigidos",
           ["FROM ubuntu:22.04                       # 1. tag fixa", "RUN apt-get update && \\",
            "    apt-get install -y nginx && \\", "    rm -rf /var/lib/apt/lists/*         # 2. um RUN, limpo",
            "COPY site/ /var/www/html/               # 3. só o necessário", "EXPOSE 80",
            "CMD [\"nginx\", \"-g\", \"daemon off;\"]       # 4. primeiro plano"],
           btitle="Dockerfile corrigido", kind="file", dark=True,
           note="Sem o daemon off; o Nginx vai para segundo plano, o processo principal termina e o container para.")
    d.code("Caça aos erros · 2", "Este Compose tem 4 problemas. Quais?",
           ["services:", "  web:", "    image: nginx:alpine", "    ports:", "      - 8080", "  banco:",
            "  image: postgres:15-alpine", "    environment:", "      POSTGRES_PASSWORD: 123", "    ports:", "      - \"5432:5432\""],
           side=["Olhe a indentação com muita atenção", "Segurança: o banco precisa de porta para fora?",
                 "O que acontece com os dados no `down`?"], btitle="docker-compose.yml", kind="file")
    d.code("Gabarito · 2", "Os 4 problemas, corrigidos",
           ["services:", "  web:", "    image: nginx:alpine", "    ports:", "      - \"8080:80\"            # 1. HOST:CONTAINER",
            "  banco:", "    image: postgres:15-alpine     # 2. indentação", "    environment:",
            "      POSTGRES_PASSWORD: ${DB_PASSWORD}   # 3. .env", "    volumes:",
            "      - dados:/var/lib/postgresql/data  # 4. persistência", "volumes:", "  dados:"],
           btitle="docker-compose.yml corrigido", kind="file", dark=True, size=12,
           note="E o ports 5432 do banco saiu: só quem está na rede do Compose precisa falar com ele.")
    d.table("Caça aos erros · 3", "Verdadeiro ou falso? Justifique", ["Afirmação", "Resposta"], [
        ["`EXPOSE 80` já publica a porta para o navegador", "F — quem publica é `-p` / `ports:`"],
        ["Na bridge padrão, containers se acham pelo nome", "F — só em rede criada por você"],
        ["`docker compose down` apaga os named volumes", "F — só com `-v`"],
        ["Apagar um arquivo num `RUN` seguinte reduz a imagem", "F — a camada anterior continua"],
        ["`depends_on` sozinho espera o banco ficar pronto", "F — precisa de `condition: service_healthy`"]], widths=[55, 45])
    d.activity(NR, "Encontre e corrija o erro — no computador",
               "Oito trechos com erro. Para cada um: diga o erro, rode e anote a mensagem, corrija e prove que funcionou.",
               ["Dockerfile sem `apt-get update`", "Nginx que para logo depois de iniciar", "Porta `-p` invertida",
                "Containers na rede padrão chamando pelo nome", "Volume não declarado no Compose",
                "`DB_HOST: localhost` dentro do Compose", "YAML com indentação errada", "`down -v` para “reiniciar”"],
               [("Arquivo", "`atividade_revisao_erros.md`"), ("Gabarito", "`gabarito_atividade_revisao_erros.md`"),
                ("Exemplo de resultado esperado", "Item 5: `service \"banco\" refers to undefined volume dados`"),
                ("Entrega", "Tabela preenchida com erro, mensagem e correção de cada item")])
    d.bullets("Tira-dúvidas aberto", "Agora é a vez de vocês", [
        "Quando usar bind mount e quando usar named volume?", "Por que meu container sobe e para em seguida?",
        "Qual a diferença entre `docker exec` e `docker run`?", "O que o `.` do `docker build -t app .` significa?",
        "Qual a diferença entre o nome do serviço e o nome do container?"],
        intro="Tragam as dúvidas da lista, do Kahoot e das atividades. Algumas que sempre aparecem:")
    d.cards("Orientações", "Como vai ser a AP2",
            [("Formato", "Prova individual e sem consulta, 10 questões, 10,0 pontos. Versões A e B."),
             ("Conteúdo", "Volumes, Dockerfile, Redes e Docker Compose."),
             ("Leve", "Caneta azul ou preta. Celular guardado e desligado.")], dark=True)
    d.end("Dúvidas?", "Boa prova! Revisem os slides de Volumes a Compose e o gabarito do Kahoot.",
          ["Roteiros: `lab-avancado/roteiro_pratico.md` e `atividade_revisao_erros.md`", "Depois da AP2: multi-stage e segurança"])
    return d
