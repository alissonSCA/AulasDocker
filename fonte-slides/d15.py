from gen import Deck

FILE = "Slides_Semana_15_Docker_Compose"
NA = "Primeiro Compose"
NC = "Web + PostgreSQL"

def build():
    d = Deck("Docker Compose", "Docker & Linux — Docker Compose")
    d.cover("Técnico em Informática · Docker & Linux", "Docker Compose", "A aplicação inteira descrita em um único arquivo",
            ["$ docker compose up -d", "✔ Network compose-2_rede_interna   Created", "✔ Volume compose-2_dados_postgres  Created",
             "✔ Container compose-2-banco-1    Started", "✔ Container compose-2-web-1      Started"])
    d.bullets("Roteiro", "O que vamos ver", [
        "Por que o Compose existe", "YAML sem medo: indentação, listas e chave-valor",
        "`services`, `image`, `ports`, `environment`, `volumes`", "Os comandos `up`, `ps`, `logs`, `exec`, `down`",
        "**Atividade A/B:** o primeiro Compose e dois serviços se achando pelo nome",
        "**Atividade C:** stack Web + PostgreSQL com volume — `down` × `down -v`"], hl=(4, 5))
    d.cards("Motivação", "A dor dos muitos `docker run`",
            [("Fácil de errar", "Uma flag esquecida e o serviço sobe sem volume ou fora da rede"),
             ("Difícil de repetir", "O colega precisa copiar os comandos exatamente iguais"),
             ("Sem histórico", "Comando digitado no terminal não vai para o Git")],
            intro="A aplicação de 2 camadas precisou de 3 comandos longos, na ordem certa. Imagine 5 serviços.")
    d.cards("Analogia", "Receita de bolo × cozinhar de cabeça",
            [("docker run (imperativo)", "“Crie a rede. Agora suba o banco com tal senha. Agora suba o site ligado no banco…”"),
             ("Compose (declarativo)", "“Quero um site e um banco, nesta rede, com este volume.” O Compose descobre como fazer.")],
            intro="Com Compose você escreve a receita: qualquer pessoa segue e chega no mesmo bolo.", dark=True, hl=1)
    d.code("YAML sem medo", "As 3 regras que resolvem 90% dos erros",
           ["# 1. chave: valor", "nome: equipe", "", "# 2. indentação com ESPAÇOS (nunca TAB)", "endereco:",
            "  cidade: Fortaleza", "  uf: CE", "", "# 3. listas com hífen", "linguagens:", "  - python", "  - go"],
           side=["Indentação define quem está dentro de quem", "Use sempre 2 espaços por nível",
                 "Um TAB escondido quebra o arquivo inteiro", "No `nano`, use a barra de espaço, não o TAB"],
           btitle="exemplo.yml", kind="file", size=12)
    d.code("Estrutura", "Anatomia de um `docker-compose.yml`",
           ["services:                # os containers da aplicação", "  web:                   # nome do serviço (vira hostname!)",
            "    image: nginx:alpine", "    ports:", "      - \"8080:80\"        # igual ao -p", "    environment:",
            "      - AMBIENTE=lab     # igual ao -e", "    volumes:", "      - ./html:/usr/share/nginx/html:ro"],
           side=["Cada serviço vira um ou mais containers", "As chaves espelham as flags do `docker run`",
                 "`services` é obrigatório", "Não precisa mais da linha `version:` (obsoleta)"],
           btitle="docker-compose.yml", kind="file", dark=True)
    d.table("Tradução", "Do `docker run` para o Compose", ["docker run", "docker-compose.yml"], [
        ["`--name web`", "nome do serviço `web:`"], ["`-p 8080:80`", "`ports: - \"8080:80\"`"],
        ["`-e CHAVE=valor`", "`environment: - CHAVE=valor`"], ["`-v ./html:/usr/share/nginx/html`", "`volumes: - ./html:/usr/share/nginx/html`"],
        ["`--network rede`", "`networks: - rede` (ou automática)"], ["`--restart always`", "`restart: always`"]], widths=[45, 55])
    d.bullets("Cuidado", "`docker-compose` ou `docker compose`?", [
        "`docker-compose` (com hífen) é a versão antiga, um programa separado",
        "`docker compose` (com espaço) é o plugin atual, integrado ao Docker",
        "No computador da equipe e no mercado: use `docker compose`",
        "Tutoriais antigos ainda usam o hífen — os subcomandos são os mesmos",
        "Confira: `docker compose version` deve mostrar `v2` ou superior"], dark=True, hl=(2,))
    d.table("Comandos essenciais", "O dia a dia com Compose", ["Comando", "O que faz"], [
        ["`docker compose up -d`", "Cria e sobe tudo que está no arquivo"], ["`docker compose ps`", "Lista os containers deste projeto"],
        ["`docker compose logs -f`", "Logs de todos os serviços (Ctrl+C sai)"], ["`docker compose exec web sh`", "Entra num serviço que está rodando"],
        ["`docker compose down`", "Para e remove containers e rede (mantém volumes)"],
        ["`docker compose down -v`", "Remove também os volumes nomeados — **apaga dados**"]], widths=[42, 58])
    d.quiz("Mudei o `docker-compose.yml`. Preciso derrubar tudo?",
           "Troquei a porta de `8080:80` para `8081:80` e quero aplicar a mudança.",
           "Sim: `down` e depois `up -d`", "Não: `up -d` de novo resolve")
    d.code("Resposta: B", "O Compose compara e recria só o que mudou",
           ["$ docker compose up -d", "✔ Container compose-1-web-1  Recreated", "$ docker compose up -d     # sem mudanças",
            "✔ Container compose-1-web-1  Running"],
           side=["Declarativo: você diz o estado final, ele ajusta", "Serviços que não mudaram nem são tocados"])

    # ---------- ATIVIDADE A/B ----------
    d.section("Prática A/B", "O primeiro Compose", "Um serviço, depois dois — e a rede que o Compose cria sozinho.",
              ["Atividade", "Em equipe"])
    d.activity(NA, "Do arquivo ao serviço no ar",
               "No computador da equipe, crie o arquivo, suba e prove cada comportamento do Compose.",
               ["Criar `~/compose-1/docker-compose.yml` com um Nginx", "Subir e testar no `curl`",
                "Acrescentar um segundo serviço e fazer um achar o outro pelo nome",
                "Derrubar e conferir que a rede sumiu"],
               [("Imagem", "`nginx:alpine`"), ("Roteiro completo", "`lab-compose/roteiro_pratico.md`"),
                ("Atenção", "Indentação **só com espaços**."), ("Permission denied?", "Use `sudo` antes de `docker`.")])
    d.code("Atividade · Primeiro Compose", "Os dois arquivos da atividade",
           ["# Parte A", "services:", "  web:", "    image: nginx:alpine", "    ports:", "      - \"8080:80\"", "",
            "# Parte B: acrescente abaixo de web", "  web2:", "    image: nginx:alpine", "    ports:", "      - \"8081:80\""],
           side=["Pasta: `~/compose-1`", "O nome da pasta vira o nome do projeto",
                 "`web2` fica no mesmo nível de `web` (2 espaços)"],
           btitle="~/compose-1/docker-compose.yml", kind="file", pill="ATIVIDADE", size=12)
    d.steps(NA, "Subir, testar e ver a rede automática", [
        ("Confira o Compose", ["$ docker compose version"], "`Docker Compose version v2...` ou superior."),
        ("Suba a Parte A e teste",
         ["$ docker compose up -d", "$ docker compose ps", "$ curl -s http://localhost:8080 | grep title"],
         "`compose-1-web-1` como `Up` com `0.0.0.0:8080->80/tcp`; o `curl` mostra `Welcome to nginx!`."),
        ("Veja a rede que o Compose criou", ["$ docker network ls | grep compose-1"],
         "Existe a rede `compose-1_default` — ninguém pediu, o Compose criou."),
    ])
    d.steps(NA, "Dois serviços se achando pelo nome", [
        ("Acrescente o `web2` (Parte B) e aplique", ["$ docker compose up -d", "$ docker compose ps"],
         "Dois containers: `compose-1-web-1` e `compose-1-web2-1`."),
        ("De dentro do `web2`, acesse o `web` pelo nome do serviço",
         ["$ docker compose exec web2 wget -qO- http://web | grep title"],
         "`<title>Welcome to nginx!</title>`: o nome do **serviço** funciona como endereço."),
        ("Veja os logs e derrube", ["$ docker compose logs web", "$ docker compose down",
                                    "$ docker network ls | grep compose-1"],
         "Os logs mostram os `GET /`. Depois do `down`, o `grep` não mostra nada: a rede sumiu."),
    ], start=4)
    d.cards("Síntese", "O que o Compose faz por você",
            [("Rede automática", "`<projeto>_default`, com DNS pelo nome do serviço"),
             ("Nomes previsíveis", "`<projeto>-<serviço>-<n>`, ex.: `compose-1-web-1`"),
             ("Um comando", "`up -d` sobe, `down` desmonta — sempre igual")], dark=True)

    # ---------- ATIVIDADE C ----------
    d.section("Prática C", "Web + banco de dados", "Uma stack de verdade: Nginx e PostgreSQL, com dados que sobrevivem ao down.",
              ["Atividade", "Em equipe"])
    d.twocode("Atividade · Web + PostgreSQL", "O arquivo da stack",
              ("docker-compose.yml (parte 1)", ["services:", "  web:", "    image: nginx:alpine", "    ports:", "      - \"8080:80\"",
                "    volumes:", "      - ./html:/usr/share/nginx/html:ro", "    networks:", "      - rede_interna"], "file"),
              ("docker-compose.yml (parte 2)", ["  banco:", "    image: postgres:15-alpine", "    environment:",
                "      POSTGRES_USER: usuario_lab", "      POSTGRES_PASSWORD: senha_lab_123", "      POSTGRES_DB: sistema_academico",
                "    volumes:", "      - dados_postgres:/var/lib/postgresql/data", "    networks:", "      - rede_interna",
                "volumes:", "  dados_postgres:", "networks:", "  rede_interna:"], "file"),
              note="Pasta: ~/compose-2 · crie também html/index.html", size=11.5)
    d.cards("Lendo o arquivo", "Três detalhes que fazem a diferença",
            [("Banco sem `ports`", "Só quem está na `rede_interna` fala com o banco."),
             ("`environment`", "O PostgreSQL lê essas variáveis na **primeira** inicialização para criar usuário e banco."),
             ("`volumes:` na raiz", "Declara o volume nomeado. Sem ele, o dado do banco morre com o container.")], hl=2)
    d.steps(NC, "Subir a stack e testar o bind mount", [
        ("Prepare a pasta", ["$ mkdir -p ~/compose-2/html && cd ~/compose-2",
                             "$ echo '<h1>Stack da Equipe no ar</h1>' > html/index.html"],
         "`ls html` mostra `index.html`. Crie o `docker-compose.yml` do slide anterior."),
        ("Suba e confira", ["$ docker compose up -d", "$ docker compose ps", "$ docker volume ls | grep dados_postgres",
                            "$ curl http://localhost:8080"],
         "`compose-2-web-1` e `compose-2-banco-1` rodando; volume `compose-2_dados_postgres`; `curl` mostra `Stack da Equipe no ar`."),
        ("Mude o site sem tocar no Docker", ["$ echo '<h1>Alterado ao vivo</h1>' > html/index.html",
                                             "$ curl http://localhost:8080"], "`<h1>Alterado ao vivo</h1>`"),
    ])
    d.steps(NC, "Gravar dados no banco", [
        ("Crie uma tabela (espere uns 5 s após o `up`)",
         ["$ docker compose exec banco psql -U usuario_lab -d sistema_academico \\",
          "    -c \"CREATE TABLE alunos (id SERIAL PRIMARY KEY, nome VARCHAR(100));\""], "`CREATE TABLE`"),
        ("Insira um registro",
         ["$ docker compose exec banco psql -U usuario_lab -d sistema_academico \\",
          "    -c \"INSERT INTO alunos (nome) VALUES ('Aluno da Equipe');\""], "`INSERT 0 1`"),
        ("Consulte", ["$ docker compose exec banco psql -U usuario_lab -d sistema_academico \\",
                      "    -c \"SELECT * FROM alunos;\""],
         "Uma linha: `1 | Aluno da Equipe` e `(1 row)`. Se aparecer `starting up`, espere e repita."),
    ], start=4)
    d.quiz("Depois de `down` e `up -d`, o aluno ainda está lá?",
           "`docker compose down` remove os containers. Depois subimos tudo de novo.",
           "Sim, o registro continua", "Não, o banco voltou vazio")
    d.steps(NC, "Resposta: A — container novo, volume antigo", [
        ("`down` **sem** `-v` e sobe de novo",
         ["$ docker compose down", "$ docker volume ls | grep dados_postgres", "$ docker compose up -d && sleep 5",
          "$ docker compose exec banco psql -U usuario_lab \\", "    -d sistema_academico -c \"SELECT * FROM alunos;\""],
         "O volume continua listado e o `SELECT` mostra **de novo** `1 | Aluno da Equipe`."),
        ("Agora `down -v`",
         ["$ docker compose down -v", "$ docker volume ls | grep dados_postgres", "$ docker compose up -d && sleep 5",
          "$ docker compose exec banco psql -U usuario_lab \\", "    -d sistema_academico -c \"SELECT * FROM alunos;\""],
         "O `grep` não mostra nada e o `SELECT` responde `ERROR: relation \"alunos\" does not exist`."),
    ], start=7)
    d.table("Atividade · Web + PostgreSQL", "Desafio da equipe: personalize a stack", ["Tarefa", "✅ Resultado esperado"], [
        ["Troque `POSTGRES_DB` pelo nome da equipe e rode `down -v` + `up -d`", "`psql -d <nome_da_equipe>` conecta"],
        ["Grave 3 registros e rode `down` + `up -d`", "O `SELECT` mostra os 3 registros"],
        ["Descubra o nome real do volume", "`docker volume ls` mostra `compose-2_dados_postgres`"],
        ["Mude `POSTGRES_PASSWORD` **sem** `-v` e suba", "A senha **não** muda: as variáveis só valem na criação do volume"]],
        widths=[55, 45], note="Entrega: print do SELECT antes e depois do down.")
    d.bullets("Ponte", "O que ainda incomoda nesta stack?", [
        "A senha do banco está escrita no arquivo — e o arquivo vai para o Git",
        "Se o web dependesse do banco, quem garante que o banco subiu primeiro?",
        "Subir não é estar pronto: o PostgreSQL leva alguns segundos para aceitar conexões",
        "A seguir: `.env`, `depends_on`, `healthcheck` e `build:`"], dark=True, hl=(3,))
    d.end("Dúvidas?", "YAML, services, ports, volumes, networks e o ciclo `up` / `down` / `down -v`.",
          ["Roteiro: `lab-compose/roteiro_pratico.md`", "A seguir: Compose avançado e revisão para a AP2"])
    return d
