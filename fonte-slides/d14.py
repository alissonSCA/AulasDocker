from gen import Deck

FILE = "Slides_Semana_14_Redes_Docker"
N1 = "Redes"
N2 = "Web + API"

def build():
    d = Deck("Redes no Docker", "Docker & Linux — Redes no Docker")
    d.cover("Técnico em Informática · Docker & Linux", "Redes no Docker",
            "Como containers conversam entre si — sem expor tudo para o mundo",
            ["$ docker exec web ping -c1 api", "ping: bad address 'api'", "# por que ele não acha o outro container?"])
    d.bullets("Roteiro", "O que vamos ver", [
        "Por que containers precisam de rede e o que é a `docker0`",
        "Os drivers `bridge`, `host` e `none`",
        "Rede criada pelo usuário: isolamento e DNS embutido",
        "**Atividade 1:** comunicação por nome e isolamento",
        "**Atividade 2:** aplicação em 2 camadas (Web + API) numa rede privada",
        "Kahoot de Redes e a motivação para o Docker Compose"], hl=(3, 4))
    d.cards("Retomada", "Até agora, só falamos com o container “de fora”",
            [("Navegador", "`http://localhost:8080` no computador da equipe"),
             ("Computador (host)", "`-p 8080:80` encaminha a porta 8080 do computador…"),
             ("Container", "…para o Nginx escutando na porta 80, lá dentro")],
            intro="O `-p HOST:CONTAINER` abre uma porta do computador para dentro do container.")
    d.quote("?", "Pergunta disparadora",
            "Como um container de site conversa com um container de banco, na mesma máquina, sem abrir porta nenhuma para o mundo?",
            "Abrir a porta do banco com -p funcionaria — mas seria como deixar o cofre da empresa na calçada.")
    d.cards("Analogia", "Rede Docker = rede interna de um prédio comercial",
            [("Andar", "Uma rede Docker"), ("Sala com ramal", "Um container com IP próprio"),
             ("Recepção", "A porta publicada com `-p` — a única ligação com a rua")],
            intro="Quem está no mesmo andar liga direto pelo nome da sala. Para falar com a rua, só pela recepção.", dark=True, hl=2)
    d.table("Teoria", "Os drivers de rede que vêm com o Docker", ["Driver", "O que faz", "Quando usar"], [
        ["`bridge`", "Rede virtual privada dentro do host; cada container ganha um IP", "Padrão — quase sempre"],
        ["`host`", "O container usa a rede da própria máquina, sem isolamento", "Desempenho extremo (raro)"],
        ["`none`", "Sem rede nenhuma, só `localhost`", "Tarefas que não podem acessar nada"],
        ["`macvlan`", "Container aparece como um aparelho físico na rede local", "Cenários avançados — só conhecer"]],
        widths=[14, 52, 34])
    d.bullets("Por baixo dos panos", "A interface `docker0` e os namespaces", [
        "Quando o Docker instala, ele cria um “switch virtual” no Linux chamado `docker0`",
        "Cada container ganha seu próprio conjunto de interfaces de rede (namespace de rede)",
        "Um “cabo virtual” (par `veth`) liga o container ao switch `docker0`",
        "Containers no mesmo switch se enxergam por IP (ex.: `172.17.0.2`)",
        "O Docker controla quem fala com quem usando regras de firewall do Linux"], dark=True)
    d.code("Demonstração", "Conhecendo as redes do computador",
           ["$ docker network ls", "NETWORK ID     NAME     DRIVER   SCOPE", "3f1a9c0b2d11   bridge   bridge   local",
            "7c2e8d4f5a66   host     host     local", "9b0d1e2f3a77   none     null     local",
            "$ docker network inspect bridge", "  \"Subnet\": \"172.17.0.0/16\",", "  \"Gateway\": \"172.17.0.1\""],
           side=["Toda instalação já vem com essas 3 redes", "Container sem `--network` cai na `bridge`",
                 "`inspect` mostra a sub-rede e quem está conectado"])
    d.quiz("Dois containers na bridge padrão se acham pelo nome?",
           "Subimos `c1` e `c2` sem `--network` e, de dentro de `c1`, rodamos `ping c2`.",
           "Sim, o ping responde", "Não, “bad address”")
    d.code("Resposta: B", "A bridge padrão não tem DNS entre containers",
           ["$ docker run -d --name c1 alpine sleep 3600", "$ docker run -d --name c2 alpine sleep 3600",
            "$ docker exec c1 ping -c2 c2", "ping: bad address 'c2'",
            "$ docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' c2",
            "172.17.0.3", "$ docker exec c1 ping -c2 172.17.0.3", "64 bytes from 172.17.0.3: seq=0 ttl=64"],
           side=["Pelo IP funciona, pelo nome não", "O IP muda toda vez que o container é recriado",
                 "Depender de IP fixo é receita para quebrar"], size=12)
    d.code("A solução", "Rede criada por você: o Docker vira o DNS",
           ["$ docker network create rede-lab", "$ docker run -d --name api --network rede-lab nginx:alpine",
            "$ docker run -d --name cliente --network rede-lab alpine sleep 3600",
            "$ docker exec cliente ping -c2 api", "PING api (172.18.0.2): 56 data bytes",
            "64 bytes from 172.18.0.2: seq=0 ttl=64 time=0.08 ms"],
           side=["Em rede criada por você, o nome do container vira hostname",
                 "Quem responde é o DNS embutido do Docker (`127.0.0.11`)",
                 "Recriou o container e o IP mudou? O nome continua funcionando"])
    d.code("Isolamento", "Redes diferentes não se enxergam",
           ["$ docker network create rede-isolada", "$ docker run -d --name isolado --network rede-isolada alpine sleep 3600",
            "$ docker exec cliente ping -c2 isolado", "ping: bad address 'isolado'",
            "$ docker network connect rede-lab isolado", "$ docker exec cliente ping -c2 isolado",
            "64 bytes from 172.18.0.4: seq=0 ttl=64"],
           side=["Cada rede é um “andar” separado", "`network connect` coloca o container em mais um andar",
                 "Um container pode estar em várias redes ao mesmo tempo", "É assim que vamos esconder o banco de dados"], size=12)
    d.table("Na prática", "Os comandos `docker network`", ["Comando", "O que faz"], [
        ["`docker network ls`", "Lista as redes"], ["`docker network create NOME`", "Cria uma rede bridge"],
        ["`docker network inspect NOME`", "Mostra sub-rede, gateway e containers conectados"],
        ["`docker run --network NOME ...`", "Sobe o container já dentro da rede"],
        ["`docker network connect / disconnect`", "Liga ou desliga um container de uma rede em execução"],
        ["`docker network rm NOME`", "Apaga a rede (sem containers conectados)"]], widths=[45, 55])

    # ---------- ATIVIDADE 1 ----------
    d.section("Prática 1", "Comunicação por nome e isolamento",
              "Provar com testes o que acabamos de ver na teoria.", ["Atividade", "Em equipe"])
    d.activity(N1, "Quatro provas sobre redes",
               "No computador da equipe, cada passo tem um resultado esperado. Confira antes de seguir.",
               ["A rede `bridge` padrão **não** resolve nomes", "Uma rede criada pela equipe **resolve**",
                "Containers conversam por HTTP **sem** publicar portas", "Redes diferentes são **isoladas**",
                "Desafio sem roteiro"],
               [("Imagens", "`alpine`, `nginx:alpine`"), ("Roteiro completo", "`lab-redes/roteiro_pratico.md`"),
                ("Permission denied?", "Use `sudo` antes de `docker`."),
                ("Entrega", "Desafio funcionando + 3 respostas curtas")])
    d.steps(N1, "Rede padrão × rede da equipe", [
        ("Liste as redes", ["$ docker network ls"], "Três redes: `bridge`, `host` e `none`."),
        ("Teste o nome na rede padrão",
         ["$ docker run -d --name c1 alpine sleep 3600", "$ docker run -d --name c2 alpine sleep 3600",
          "$ docker exec c1 ping -c 2 c2"], "`ping: bad address 'c2'`"),
        ("Crie a rede e teste de novo",
         ["$ docker network create rede-lab", "$ docker run -d --name api --network rede-lab nginx:alpine",
          "$ docker run -d --name cliente --network rede-lab alpine sleep 3600", "$ docker exec cliente ping -c 2 api"],
         "`PING api (172.18.0.2)` … `2 packets received, 0% packet loss`."),
    ])
    d.steps(N1, "HTTP sem porta publicada e isolamento", [
        ("Acesse o Nginx `api` de dentro do `cliente` e depois pelo computador",
         ["$ docker exec cliente wget -qO- http://api | grep title", "$ curl http://localhost"],
         "O `wget` mostra `<title>Welcome to nginx!</title>`. O `curl` **falha**: a `api` não tem `-p`."),
        ("Crie uma rede isolada e tente alcançá-la",
         ["$ docker network create rede-isolada", "$ docker run -d --name isolado --network rede-isolada alpine sleep 3600",
          "$ docker exec cliente ping -c 2 isolado"], "`ping: bad address 'isolado'`"),
        ("Conecte o `isolado` à `rede-lab`",
         ["$ docker network connect rede-lab isolado", "$ docker exec cliente ping -c 2 isolado"],
         "O ping funciona: o container agora está nas duas redes."),
    ], start=4)
    d.table("Atividade · Redes", "Desafio sem roteiro: monte e prove", ["Teste", "✅ Resultado esperado"], [
        ["`docker exec app ping -c 1 banco`", "Funciona (`1 packets received`)"],
        ["`docker exec intruso ping -c 1 banco`", "`ping: bad address 'banco'`"],
        ["`docker network inspect rede-desafio`", "Lista `banco` e `app`, mas **não** `intruso`"]],
        intro="Crie a `rede-desafio` com os containers `banco` e `app` (alpine, `sleep 3600`) e um container `intruso` na rede padrão.",
        note="Limpeza: docker rm -f c1 c2 api cliente isolado banco app intruso · docker network rm rede-lab rede-isolada rede-desafio",
        widths=[50, 50])
    d.quote("!", "Redes, em uma frase", "Na rede que você cria, o nome do container é o endereço dele.",
            "A seguir: montar uma aplicação de duas camadas usando exatamente isso.")

    # ---------- ATIVIDADE 2 ----------
    d.section("Prática 2", "Aplicação em 2 camadas", "Um site que chama uma API pelo nome — e só o site fica exposto.",
              ["Atividade", "Kahoot"])
    d.cards("O desafio", "Web na frente, API escondida",
            [("Navegador", "Acessa `http://localhost:8080`"),
             ("web (Nginx)", "Publicado com `-p 8080:80`. Repassa `/api/` para `http://api`"),
             ("api (Nginx)", "**Sem** `-p`. Só existe dentro da `rede-app`")],
            intro="A API existe e responde, mas ninguém de fora consegue chegar nela diretamente.", hl=2)
    d.steps(N2, "Criar a rede e subir a API", [
        ("Crie a rede e a página da API",
         ["$ docker network create rede-app", "$ mkdir -p ~/lab-redes/api && cd ~/lab-redes",
          "$ echo 'API da equipe: OK' > api/index.html"],
         "`cat api/index.html` mostra `API da equipe: OK`."),
        ("Suba a API **sem** `-p`",
         ["$ docker run -d --name api --network rede-app \\",
          "    -v ~/lab-redes/api:/usr/share/nginx/html:ro nginx:alpine", "$ docker ps --filter name=api"],
         "Container `api` como `Up` e a coluna PORTS mostra só `80/tcp` (nada de `0.0.0.0`)."),
    ])
    d.code("Atividade · Web + API", "Configurar o web como proxy",
           ["server {", "    listen 80;", "    location / {", "        return 200 'Site da equipe\\n';", "    }",
            "    location /api/ {", "        proxy_pass http://api/;   # nome do container!", "    }", "}"],
           side=["Crie com `nano ~/lab-redes/default.conf`", "`proxy_pass` repassa o pedido para outro servidor",
                 "Não há IP em lugar nenhum — só o nome `api`"],
           btitle="~/lab-redes/default.conf", kind="file", pill="ATIVIDADE")
    d.steps(N2, "Subir o web e testar", [
        ("Suba o web na mesma rede, com porta publicada",
         ["$ docker run -d --name web --network rede-app -p 8080:80 \\",
          "    -v ~/lab-redes/default.conf:/etc/nginx/conf.d/default.conf:ro nginx:alpine"],
         "`docker ps` mostra `web` como `Up` com `0.0.0.0:8080->80/tcp`."),
        ("Teste as duas rotas", ["$ curl http://localhost:8080", "$ curl http://localhost:8080/api/"],
         "`Site da equipe` e depois `API da equipe: OK`: o pedido entrou pelo web e foi repassado para a api."),
        ("Mude o texto da API **sem recriar nada**",
         ["$ echo 'API versao 2' > api/index.html", "$ curl http://localhost:8080/api/"],
         "`API versao 2` — o bind mount entrega o arquivo novo na hora."),
    ], start=3)
    d.steps(N2, "Provas extras", [
        ("Recrie a api e teste: o IP mudou, o site continua?",
         ["$ docker rm -f api", "$ docker run -d --name api --network rede-app \\",
          "    -v ~/lab-redes/api:/usr/share/nginx/html:ro nginx:alpine", "$ docker restart web",
          "$ curl http://localhost:8080/api/"],
         "Continua respondendo: o web acha a api pelo **nome**, não pelo IP."),
        ("Um container fora da rede tenta chegar na api", ["$ docker run --rm alpine wget -qO- http://api"],
         "`wget: bad address 'api'` — só quem está na `rede-app` enxerga a API."),
        ("Limpe tudo", ["$ docker rm -f web api && docker network rm rede-app"], "`docker network ls` volta a ter só as 3 redes padrão."),
    ], start=6)
    d.table("Se der errado", "Problemas comuns no laboratório", ["Sintoma", "Causa provável", "Correção"], [
        ["`502 Bad Gateway`", "web e api em redes diferentes", "`docker network inspect` e `connect`"],
        ["web para logo ao subir: `host not found in upstream \"api\"`", "web subiu antes da api existir", "Suba a api primeiro e recrie o web"],
        ["`port is already allocated`", "Outro container usando a 8080", "`docker rm -f` no antigo"],
        ["Página padrão do Nginx", "O `default.conf` não foi montado", "Confira o caminho no `-v`"]], size=13, widths=[36, 32, 32])
    d.quote("K", "Hora do Kahoot", "Kahoot de Redes: 20 questões sobre drivers, DNS embutido, isolamento e portas.",
            "Arquivo: kahoot-redes.md · paramos a cada 5 perguntas para comentar as respostas.")
    d.twocode("Fechando", "Viu quantos comandos foram necessários?",
              ("hoje: comandos longos", ["$ docker network create rede-app", "$ docker run -d --name api \\",
                "    --network rede-app \\", "    -v ~/lab-redes/api:/usr/share/... \\", "    nginx:alpine",
                "$ docker run -d --name web \\", "    --network rede-app -p 8080:80 \\", "    -v ~/lab-redes/default.conf:/etc/... \\",
                "    nginx:alpine"], "term"),
              ("a seguir: docker-compose.yml", ["services:", "  api:", "    image: nginx:alpine", "  web:",
                "    image: nginx:alpine", "    ports:", "      - \"8080:80\"", "# + 1 comando: docker compose up -d"], "file"),
              note="E se fossem 5 serviços? A seguir: Docker Compose.", size=12)
    d.end("Dúvidas?", "Drivers, `docker0`, rede customizada, DNS embutido e isolamento.",
          ["Roteiro: `lab-redes/roteiro_pratico.md`", "A seguir: Docker Compose"])
    return d
