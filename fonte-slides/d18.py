from gen import Deck

FILE = "Slides_Semana_18_Registries_Distribuicao"
NR = "Registry"
NB = "Caça ao Bug"

def build():
    d = Deck("Distribuir e diagnosticar", "Docker & Linux — Registries, Troubleshooting e Projeto")
    d.cover("Técnico em Informática · Docker & Linux", "Distribuir e diagnosticar",
            "Levar a imagem para outras máquinas — e descobrir por que um container caiu",
            ["$ docker push localhost:5000/equipe/app-go:1.0.0", "1.0.0: digest: sha256:4f2a... size: 739",
             "$ docker ps -a", "bug3   Exited (137) 3 seconds ago   # o que é 137?"])
    d.bullets("Roteiro", "O que vamos ver", [
        "Anatomia do nome de uma imagem", "Tags e versionamento semântico",
        "**Atividade:** um registry privado com `registry:2`",
        "Códigos de saída e ferramentas de diagnóstico", "**Atividade:** Caça ao Bug — 6 containers quebrados",
        "Lançamento do Projeto Integrador"], hl=(2, 4))

    # ---------- REGISTRY ----------
    d.section("Teoria", "Distribuição de imagens", "A imagem que vocês construíram só existe no computador da equipe. Como ela chega no servidor?",
              ["Teórico-prática"])
    d.cards("Analogia", "Registry = biblioteca de imagens",
            [("Registry", "A biblioteca (Docker Hub, GitHub, um servidor da empresa)"),
             ("Repositório", "A estante de um livro: `nginx`, `postgres`, `equipe/app-go`"),
             ("Tag", "A edição do livro: `1.27`, `alpine`, `1.0.0`")],
            intro="Vocês já usam um registry: toda vez que o Docker baixa `nginx`, ele busca no Docker Hub.", dark=True)
    d.code("Anatomia", "O nome completo de uma imagem",
           ["[registry[:porta]/][namespace/]repositorio[:tag]", "", "nginx", "# é na verdade:", "docker.io/library/nginx:latest", "",
            "localhost:5000/equipe/app-go:1.0.0", "# registry: localhost:5000   namespace: equipe",
            "# repositório: app-go          tag: 1.0.0"],
           side=["Sem registry → Docker Hub (`docker.io`)", "Sem namespace → `library` (imagens oficiais)", "Sem tag → `latest`"],
           btitle="nomes de imagem", kind="file")
    d.quiz("`latest` é sempre a versão mais nova?", "Você baixou `minha-app:latest` meses atrás. Hoje, alguém baixa `minha-app:latest` de novo.",
           "Sim, é garantido", "Não: é só um nome")
    d.bullets("Resposta: B", "`latest` é só uma etiqueta como qualquer outra", [
        "`latest` é a tag usada quando ninguém informa uma — não é atualizada automaticamente",
        "A mesma tag pode apontar para conteúdos diferentes em dias diferentes",
        "Em produção: sempre uma tag de versão, nunca só `latest`",
        "Vale para o `FROM` do Dockerfile e para o `image:` do Compose"], dark=True)
    d.table("Versionamento semântico", "MAIOR.MENOR.CORREÇÃO", ["Mudou", "Exemplo", "Significa"], [
        ["CORREÇÃO", "`1.0.0` → `1.0.1`", "Conserto de bug, nada quebra"], ["MENOR", "`1.0.1` → `1.1.0`", "Recurso novo, compatível"],
        ["MAIOR", "`1.1.0` → `2.0.0`", "Mudança que pode quebrar quem usa"],
        ["Várias tags juntas", "`1.1.0`, `1.1`, `1`", "A mesma imagem, níveis de fixação diferentes"]], widths=[22, 30, 48])
    d.table("Comandos", "O ciclo tag → push → pull", ["Comando", "O que faz"], [
        ["`docker tag ORIGEM DESTINO`", "Cria um novo nome para a mesma imagem (não copia nada)"],
        ["`docker login [registry]`", "Autentica no registry"], ["`docker push NOME:TAG`", "Envia as camadas para o registry"],
        ["`docker pull NOME:TAG`", "Baixa do registry"], ["`docker rmi NOME:TAG`", "Remove o nome local"]], widths=[40, 60])
    d.cards("Por que privado?", "Por que empresas têm o próprio registry",
            [("Propriedade", "O código da empresa não vai para um site público"),
             ("Velocidade", "Baixar pela rede local é muito mais rápido do que pela internet"),
             ("Controle", "Só imagens aprovadas e verificadas entram em produção")])

    d.section("Prática 1", "Registry privado", "Subir um registry no computador da equipe, enviar, consultar e baixar de volta.",
              ["Atividade", "Em equipe"])
    d.activity(NR, "Tags e registry privado", "Usa a imagem `app-go:leve` da atividade de multi-stage.",
               ["Subir o registry na porta 5000", "Taguear a imagem com `1.0.0` e `latest`", "Enviar com `push`",
                "Consultar o catálogo pela API", "Apagar a imagem local e rodar direto do registry", "Publicar a versão `1.1.0`"],
               [("Imagens", "`registry:2`, `app-go:leve`"), ("Roteiro completo", "`lab-registry/roteiro_distribuicao.md`"),
                ("Sem a app-go:leve?", "Em `~/multistage`: `docker build -f Dockerfile.multistage -t app-go:leve .`"),
                ("Permission denied?", "Use `sudo` antes de `docker`.")])
    d.code("Atividade · Registry", "O registry oficial é… uma imagem Docker",
           ["services:", "  registry:", "    image: registry:2", "    ports:", "      - \"5000:5000\"", "    volumes:",
            "      - dados_registry:/var/lib/registry", "volumes:", "  dados_registry:"],
           side=["Pasta: `~/lab-registry`", "As imagens enviadas ficam num volume nomeado", "`localhost:5000` é aceito sem HTTPS"],
           btitle="~/lab-registry/docker-compose.yml", kind="file", pill="ATIVIDADE")
    d.steps(NR, "Subir, taguear e enviar", [
        ("Suba o registry", ["$ cd ~/lab-registry && docker compose up -d", "$ curl -i http://localhost:5000/v2/"],
         "`HTTP/1.1 200 OK` e corpo `{}`."),
        ("Crie duas tags", ["$ docker tag app-go:leve localhost:5000/equipe/app-go:1.0.0",
                            "$ docker tag app-go:leve localhost:5000/equipe/app-go:latest", "$ docker images | grep app-go"],
         "Três linhas com o **mesmo IMAGE ID**: tag é só mais um nome."),
        ("Envie as duas", ["$ docker push localhost:5000/equipe/app-go:1.0.0", "$ docker push localhost:5000/equipe/app-go:latest"],
         "1º push: camadas `Pushed`. 2º push: `Layer already exists`."),
    ])
    d.steps(NR, "Consultar e baixar de volta", [
        ("Consulte a API", ["$ curl http://localhost:5000/v2/_catalog", "$ curl http://localhost:5000/v2/equipe/app-go/tags/list"],
         "`{\"repositories\":[\"equipe/app-go\"]}` e `\"tags\":[\"1.0.0\",\"latest\"]`."),
        ("Apague a cópia local e rode direto do registry",
         ["$ docker rmi localhost:5000/equipe/app-go:1.0.0 localhost:5000/equipe/app-go:latest",
          "$ docker run -d --name teste-registry -p 8085:8080 localhost:5000/equipe/app-go:1.0.0",
          "$ curl http://localhost:8085"],
         "`Unable to find image locally` → `Pulling from equipe/app-go` → o `curl` responde `🚀 Servidor Go...`"),
        ("Derrube e suba o registry", ["$ docker compose down && docker compose up -d", "$ curl http://localhost:5000/v2/_catalog"],
         "`equipe/app-go` continua lá: os dados estão no volume."),
    ], start=4)
    d.table("Atividade · Registry", "Desafio: publique a 1.1.0", ["Tarefa", "✅ Resultado esperado"], [
        ["Em `main.go`, troque o texto `Ambiente: ...` por `Ambiente: Versão 1.1.0` e reconstrua", "Build sem erro"],
        ["Tagueie como `localhost:5000/equipe/app-go:1.1.0` e `:latest` e envie", "`push` das duas tags"],
        ["`curl .../v2/equipe/app-go/tags/list`", "Tags `1.0.0`, `1.1.0` e `latest`"],
        ["Rode a `1.0.0` e a `1.1.0` em portas diferentes", "A `1.0.0` mostra o texto antigo; a `1.1.0`, `Versão 1.1.0`"]],
        widths=[58, 42], note="Para casa (opcional): conta no Docker Hub, docker login e push como seuusuario/app-go:1.0.0")

    # ---------- TROUBLESHOOTING ----------
    d.section("Teoria", "Troubleshooting", "Quando algo dá errado: ler os sinais, achar a causa, corrigir.", ["Teórico-prática"])
    d.table("Quando as coisas dão errado", "O que o código de saída está dizendo", ["Código", "Significado", "Primeiro passo"], [
        ["Exit 0", "O processo terminou com sucesso", "Servidor? Ele foi para segundo plano (`daemon off;`)"],
        ["Exit 1", "Erro dentro da aplicação", "`docker logs <container>`"],
        ["Exit 127", "Comando não encontrado", "Confira o `CMD`/`ENTRYPOINT` e o `PATH`"],
        ["Exit 137", "Morto à força (128 + 9 = SIGKILL), geralmente falta de memória", "`docker inspect -f '{{.State.OOMKilled}}'`"],
        ["Reinicia sem parar", "Falha ao iniciar + `restart: always`", "`docker logs` e `docker update --restart=no`"]],
        size=13, widths=[18, 40, 42])
    d.table("Caixa de ferramentas", "Os comandos de diagnóstico", ["Comando", "Para quê"], [
        ["`docker ps -a`", "Ver também os containers parados e o código de saída"],
        ["`docker logs -f --tail 50 <c>`", "Ler o que a aplicação escreveu"],
        ["`docker inspect -f '{{.State.ExitCode}}' <c>`", "Extrair um campo específico"],
        ["`docker stats --no-stream`", "CPU, memória e rede de cada container"],
        ["`docker top <c>`", "Processos rodando lá dentro"], ["`docker exec -it <c> sh`", "Entrar e investigar por dentro"]], widths=[48, 52])
    d.bullets("Método", "Checklist mental de troubleshooting", [
        "**1. Está rodando?** `docker ps -a` — qual o STATUS e o código?",
        "**2. O que ele disse?** `docker logs` — a resposta quase sempre está aqui",
        "**3. Como foi configurado?** `docker inspect` — portas, rede, variáveis, usuário",
        "**4. Está sem recurso?** `docker stats` — memória perto do limite?",
        "**5. Fala com os outros?** `docker network inspect` e `ping` pelo nome"], dark=True)

    d.section("Prática 2", "Caça ao Bug", "Cada equipe provoca 6 defeitos no próprio computador, investiga e corrige.", ["Atividade", "Em equipe"])
    d.activity(NB, "Seis containers quebrados",
               "Para cada bug: rode o comando, investigue com o checklist, anote a causa e corrija. Só depois confira o gabarito.",
               ["Bug 1 — o site que não fica no ar", "Bug 2 — comando que não existe", "Bug 3 — falta de memória",
                "Bug 4 — reinicia sem parar", "Bug 5 — porta ocupada", "Bug 6 — a aplicação não acha o banco"],
               [("Imagens", "`alpine`, `nginx:alpine`"), ("Roteiro completo", "`atividade_caca_ao_bug.md` (gabarito escondido em cada bug)"),
                ("Apoio", "`guia_troubleshooting.md`"),
                ("Entrega", "Tabela: estado/código, comando que revelou a causa, causa e correção")])
    d.steps(NB, "Bugs 1 a 3 — provoque e investigue", [
        ("Bug 1", ["$ docker run -d --name bug1 -p 8080:80 nginx:alpine nginx", "$ docker ps -a --filter name=bug1"],
         "Anote o STATUS e o código. **Pergunta:** por que um servidor web terminou?"),
        ("Bug 2", ["$ docker run --name bug2 alpine sh -c \"pytohn --version\"", "$ docker inspect -f '{{.State.ExitCode}}' bug2"],
         "Anote a mensagem e o código. **Pergunta:** o que o código significa?"),
        ("Bug 3", ["$ docker run --name bug3 --memory 20m --memory-swap 20m alpine \\",
                   "    sh -c \"dd if=/dev/zero bs=1M count=200 2>/dev/null | tail\"",
                   "$ docker inspect -f 'ExitCode={{.State.ExitCode}} OOMKilled={{.State.OOMKilled}}' bug3"],
         "Anote os dois valores. **Pergunta:** quem matou o processo?"),
    ])
    d.steps(NB, "Bugs 4 a 6 — provoque e investigue", [
        ("Bug 4", ["$ docker run -d --name bug4 --restart always alpine sh -c \"echo iniciando; sleep 2; exit 1\"",
                   "$ sleep 15; docker inspect -f '{{.State.Status}} {{.RestartCount}}' bug4", "$ docker logs bug4"],
         "Anote o `RestartCount` e quantas vezes aparece `iniciando`."),
        ("Bug 5", ["$ docker run -d --name web-a -p 8090:80 nginx:alpine", "$ docker run -d --name web-b -p 8090:80 nginx:alpine"],
         "Anote a mensagem do segundo comando e o STATUS de `web-b` no `docker ps -a`."),
        ("Bug 6", ["$ docker network create rede-bug", "$ docker run -d --name banco --network rede-bug alpine sleep 3600",
                   "$ docker run --rm --name app alpine ping -c 2 banco"],
         "Anote a mensagem. **Dica:** `docker network inspect rede-bug`."),
    ], start=4)
    d.table("Gabarito · Caça ao Bug", "O que cada equipe deveria ter encontrado", ["Bug", "✅ Resultado esperado", "Causa", "Correção"], [
        ["1", "`Exited (0)`", "`nginx` sem `daemon off` vai para segundo plano", "Rodar sem o comando `nginx` (CMD padrão)"],
        ["2", "`sh: pytohn: not found` · `127`", "Comando não existe na imagem", "Comando certo ou imagem que o tenha"],
        ["3", "`ExitCode=137 OOMKilled=true`", "Usou ~200 MB com limite de 20 MB", "`--memory 300m --memory-swap 300m`"],
        ["4", "`RestartCount` > 0 e subindo; vários `iniciando`", "Sai com erro + `--restart always`", "`docker update --restart=no bug4` e corrigir"],
        ["5", "`port is already allocated` · `web-b` em `Created`", "Duas coisas na mesma porta", "Outra porta: `-p 8091:80`"],
        ["6", "`ping: bad address 'banco'`", "`app` ficou na rede padrão", "`--network rede-bug`"]],
        size=12, widths=[6, 32, 31, 31],
        note="Limpeza: docker rm -f bug1 bug2 bug3 bug4 web-a web-b banco · docker network rm rede-bug")

    # ---------- PROJETO ----------
    d.quote("★", "Projeto Integrador",
            "Uma aplicação de 3 camadas, construída e orquestrada pela equipe, com tudo o que vimos na disciplina.",
            "Especificação: projeto-integrador/especificacao_projeto.md · equipes de até 3 alunos")
    d.cards("Arquitetura exigida", "As 3 camadas do projeto",
            [("Frontend / proxy", "Nginx. **Única** camada com porta publicada. Fica só na `rede-publica`."),
             ("Backend / API", "Python, Node, Go ou PHP. Dockerfile próprio: multi-stage ou Alpine, `USER` não-root, `.dockerignore`. Nas duas redes."),
             ("Banco de dados", "PostgreSQL, MariaDB ou MongoDB. Sem porta no host, volume nomeado, `healthcheck`. Só na `rede-privada`.")])
    d.table("Como será avaliado", "Rubrica do projeto (10 pontos)", ["Critério", "Peso"], [
        ["Dockerfile e otimização (cache, imagem leve, `.dockerignore`)", "2,0"], ["Segurança (non-root, sem senha no Dockerfile)", "1,5"],
        ["Redes e isolamento (`publica` × `privada`, banco escondido)", "2,0"], ["Persistência (dados sobrevivem a `down` + `up`)", "1,5"],
        ["Compose e `.env` (sem erros, `.env.example`, `depends_on`)", "1,5"], ["Demonstração e domínio na banca", "1,5"]], widths=[82, 18])
    d.activity("Projeto", "Primeiros passos da equipe", "Antes de escrever código, a arquitetura no papel.",
               ["Formem as equipes (até 3 pessoas) e escolham um tema: biblioteca, cardápio, agenda, placar…",
                "Escolham a linguagem do backend e o banco", "Desenhem: serviços, redes, volume e a única porta publicada",
                "Listem as variáveis do `.env.example`", "Mostrem o desenho ao professor"],
               [("Resultado esperado", "Desenho com 3 serviços, 2 redes (banco só na privada), 1 volume e 1 porta publicada"),
                ("Prazo", "Definido pelo professor"),
                ("Entrega final", "Pasta com `Dockerfile`, `docker-compose.yml`, `.env.example`, `.dockerignore` e `README.md`"),
                ("Dica", "A stack do Compose avançado já tem metade do projeto")])
    d.end("Dúvidas?", "Registry, tags, códigos de saída, diagnóstico — e o projeto começando.",
          ["Revisem o Kahoot 03 em `kahoot-distribuicao-e-seguranca.md`", "Tragam o projeto andando para a mentoria"])
    return d
