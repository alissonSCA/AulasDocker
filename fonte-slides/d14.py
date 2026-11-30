from gen import Deck
import fig14 as F

FILE = "Slides_Semana_14_Redes_Docker"
EX = "Exercício prático"


def build():
    d = Deck("Redes no Docker", "Docker & Linux — Redes no Docker")
    d.cover("Técnico em Informática · Docker & Linux", "Redes no Docker",
            "Como containers conversam entre si — sem expor tudo para o mundo",
            ["$ docker exec site ping -c 2 banco", "ping: bad address 'banco'", "# por que ele não acha o outro container?"])
    d.bullets("Roteiro", "O que vamos ver", [
        "**Por que** containers precisam de rede — com a loja online da turma",
        "Como o Docker liga os containers: drivers e a `docker0`",
        "Rede criada por você: os containers se acham **pelo nome**",
        "Os comandos `docker network`, um por um, pedaço por pedaço",
        "**Exercício prático:** montar a rede da cantina e provar que funciona",
        "Kahoot de Redes"], hl=(4,))

    # ---------- POR QUE PRECISAMOS DE REDE ----------
    d.figure("O problema", "Um sistema de verdade nunca é um container só", F.loja(),
             intro="Exemplo: a loja online da turma. Cada parte faz uma coisa e roda no seu próprio container.")
    d.figure("Retomada", "Até agora, só falamos com o container “de fora”", F.porta(),
             intro="O `-p HOST:CONTAINER` abre uma porta do computador e leva o pedido para dentro do container.",
             note="Isso resolve a conversa navegador → container. E a conversa container → container?")
    d.quote("?", "Pergunta disparadora",
            "Como o site conversa com o banco, na mesma máquina, sem abrir a porta do banco para o mundo?",
            "Vamos comparar duas ideias. Uma funciona, mas é perigosa. A outra é a que se usa de verdade.")
    d.figure("Ideia 1 · funciona, mas é perigosa", "Abrir uma porta para o banco também", F.ideia_ruim(),
             below=["Com `-p 5432:5432` o site até consegue chegar no banco…",
                   "…mas **qualquer pessoa** que alcance o computador também consegue",
                   "É como deixar o cofre da loja na calçada"])
    d.figure("Ideia 2 · o jeito certo", "Uma rede privada só para os containers", F.ideia_boa(),
             below=["Site e banco entram na **mesma rede** e conversam lá dentro",
                   "Só o site tem porta aberta para fora",
                   "O banco **não tem** `-p`: de fora, ninguém chega nele"])
    d.figure("Analogia", "Rede Docker = o Wi‑Fi da sua casa", F.wifi(),
             side=["**Wi‑Fi da casa** = uma rede Docker",
                   "**Aparelhos** = containers: quem está no mesmo Wi‑Fi se enxerga",
                   "**Roteador** = a porta publicada com `-p`: a única ligação com a rua",
                   "**Vizinho** = container de outra rede: não entra"])

    # ---------- COMO O DOCKER FAZ ----------
    d.table("Teoria", "Os tipos de rede (drivers) que vêm com o Docker", ["Driver", "O que faz", "Pense assim"], [
        ["`bridge`", "Rede privada dentro do computador; cada container ganha um IP. **É o padrão.**",
         "O Wi‑Fi particular dos containers"],
        ["`host`", "O container usa a rede do computador direto, sem isolamento. Dois containers na porta 80 **brigam**.",
         "Sem parede nenhuma: tudo no mesmo cômodo"],
        ["`none`", "Sem rede: o container só enxerga ele mesmo (`lo`, o `localhost`).", "Modo avião"],
        ["`macvlan`", "O container aparece como um aparelho de verdade na rede local.", "Avançado — só saber que existe"]],
        widths=[12, 55, 33], note="Na prática do dia a dia, quase tudo é `bridge`.")
    d.figure("Por baixo dos panos", "A `docker0`: o switch virtual do Docker", F.docker0(),
             side=["Ao instalar, o Docker cria um “switch virtual” chamado `docker0`",
                   "Cada container é ligado a ele por um “cabo virtual” (`veth`) e ganha um IP",
                   "Quem está no mesmo switch se alcança pelo IP",
                   "Quem pode falar com quem? O Docker controla com regras de firewall (`iptables`)"])
    d.anatomy("Comando 1 · ver", "`docker network ls` — quais redes existem?", [
        ("docker network", "O “departamento de redes” do Docker. Todo comando de rede começa assim."),
        ("ls", "**Listar**. É o mesmo `ls` que você já usa no Linux para listar arquivos.")],
        out=["$ docker network ls", "NETWORK ID     NAME     DRIVER   SCOPE", "3f1a9c0b2d11   bridge   bridge   local",
             "7c2e8d4f5a66   host     host     local", "9b0d1e2f3a77   none     null     local"],
        side=["`NAME` é o nome que usamos nos outros comandos", "`DRIVER` é o tipo da rede",
              "Essas 3 já vêm prontas. Container sem `--network` cai na `bridge`"])

    # ---------- O PROBLEMA DO NOME ----------
    d.quiz("Dois containers na rede padrão se acham pelo nome?",
           "Subimos `c1` e `c2` sem dizer a rede e, de dentro de `c1`, rodamos `ping c2`.",
           "Sim, o ping responde", "Não, “bad address”")
    d.code("Resposta: B", "Na rede padrão, só pelo IP",
           ["$ docker run -d --name c1 alpine sleep 3600", "$ docker run -d --name c2 alpine sleep 3600",
            "$ docker exec c1 ping -c 2 c2", "ping: bad address 'c2'            # pelo nome: não acha",
            "$ docker inspect c2 | grep IPAddress", "    \"IPAddress\": \"172.17.0.3\",",
            "$ docker exec c1 ping -c 2 172.17.0.3", "64 bytes from 172.17.0.3: seq=0   # pelo IP: funciona"],
           side=["A rede `bridge` padrão **não** traduz nomes", "O IP muda cada vez que o container é recriado",
                 "Depender de IP decorado é receita para quebrar"], size=12.5)
    d.figure("O que está faltando", "Uma lista de contatos para os containers", F.contatos(),
             intro="Ninguém decora número de telefone: a gente salva o contato. Em rede, quem faz esse papel é o **DNS**.",
             note="Se a sua mãe trocar de número, você só atualiza o contato. O nome “Mãe” continua funcionando.")

    # ---------- A SOLUÇÃO, COMANDO A COMANDO ----------
    d.anatomy("Comando 2 · criar", "`docker network create` — criando a sua rede", [
        ("docker network", "Departamento de redes."),
        ("create", "**Criar** uma rede nova."),
        ("rede-loja", "O **nome** que você escolhe. Sem espaços e sem acentos.")],
        out=["$ docker network create rede-loja", "a1b2c3d4e5f6...            # o ID da rede: deu certo",
             "$ docker network ls", "NETWORK ID     NAME        DRIVER   SCOPE",
             "a1b2c3d4e5f6   rede-loja   bridge   local", "..."],
        side=["Não disse o tipo? Vem `bridge`", "Ganha uma faixa de IPs só dela (ex.: `172.18.0.x`)",
              "Já nasce com a “lista de contatos” (DNS) ligada"])
    d.anatomy("Comando 3 · entrar na rede", "`docker run --network` — o container já nasce na rede", [
        ("docker run", "Cria e liga um container. Esse você já conhece."),
        ("-d", "Em segundo plano: o terminal fica livre."),
        ("--name banco", "O nome do container. **Na rede, o nome vira o endereço dele.**"),
        ("--network rede-loja", "**A novidade de hoje:** em qual rede ele entra."),
        ("alpine", "A imagem usada."),
        ("sleep 3600", "Um comando só para o container ficar ligado por 1 hora.")],
        out=["# o site entra do mesmo jeito — e ainda ganha uma porta para fora com -p",
             "$ docker run -d --name site --network rede-loja -p 8080:80 nginx:alpine"], otitle="e o site?")
    d.anatomy("Comando 4 · testar", "`docker exec … ping` — tem alguém aí?", [
        ("docker exec", "Roda um comando **dentro** de um container ligado."),
        ("site", "Em qual container: quem vai “fazer a ligação”."),
        ("ping", "Pergunta “você está aí?” e espera a resposta."),
        ("-c 2", "Pergunta só **2 vezes**. Sem isso, não para (`Ctrl+C`)."),
        ("banco", "Para quem: o **nome** do outro container.")], cols=5,
        out=["$ docker exec site ping -c 2 banco", "PING banco (172.18.0.2): 56 data bytes",
             "64 bytes from 172.18.0.2: seq=0 ttl=64 time=0.08 ms", "64 bytes from 172.18.0.2: seq=1 ttl=64 time=0.10 ms",
             "2 packets transmitted, 2 packets received, 0% packet loss"],
        side=["O Docker trocou `banco` por `172.18.0.2` sozinho", "Recriou o banco e o IP mudou? O nome continua valendo"])
    d.table("Lendo a resposta", "O que o `ping` está te dizendo", ["Apareceu na tela", "Significa", "O que conferir"], [
        ["`64 bytes from 172.18.0.2 …`", "Achou o container e ele respondeu", "Tudo certo!"],
        ["`ping: bad address 'banco'`", "Não achou ninguém com esse **nome**",
         "Os dois estão na mesma rede? É uma rede criada por você? O nome está certo?"],
        ["`100% packet loss`", "Achou o endereço, mas ninguém respondeu", "O container de destino está ligado? (`docker ps`)"]],
        widths=[32, 30, 38], note="`bad address` é o erro mais comum do laboratório: quase sempre é container na rede errada.")
    d.figure("Resumo", "Rede padrão × rede criada por você", F.padrao_x_criada(),
             note="Quem responde pelos nomes é o DNS embutido do Docker, no endereço `127.0.0.11` — só em redes criadas por você.")
    d.anatomy("Comando 5 · investigar", "`docker network inspect` — quem está nessa rede?", [
        ("docker network", "Departamento de redes."),
        ("inspect", "**Inspecionar**: mostra todos os detalhes."),
        ("rede-loja", "O nome da rede que você quer ver.")],
        out=["$ docker network inspect rede-loja", "  \"Subnet\": \"172.18.0.0/16\",       # faixa de IPs da rede",
             "  \"Gateway\": \"172.18.0.1\",         # a saída da rede", "  \"Containers\": {",
             "    \"Name\": \"banco\", \"IPv4Address\": \"172.18.0.2/16\"", "    \"Name\": \"site\",  \"IPv4Address\": \"172.18.0.3/16\""],
        side=["A saída é longa. Procure o bloco `Containers`", "Deu `bad address`? Comece conferindo aqui",
              "Só o que interessa: `… | grep Name`"])
    d.code("Dentro × fora", "O `-p` é só para quem está fora do Docker",
           ["# de DENTRO da rede: nome do container + porta do container (80)",
            "$ docker exec banco wget -qO- http://site | grep title", "<title>Welcome to nginx!</title>", "",
            "# de FORA (seu navegador, o curl): localhost + porta publicada (8080)",
            "$ curl -s http://localhost:8080 | grep title", "<title>Welcome to nginx!</title>"],
           side=["Na mesma rede, os containers se falam **sem** `-p`", "`-p` abre a porta para o computador e para a rua",
                 "O `banco` não tem `-p`: de fora, ele nem aparece"], size=12.5)

    # ---------- ISOLAMENTO ----------
    d.figure("Isolamento", "Redes diferentes não se enxergam", F.isolamento(),
             intro="Subimos um `visitante` sem dizer a rede. Ele cai na `bridge` padrão — do outro lado da parede.")
    d.anatomy("Comando 6 · ligar e desligar", "`docker network connect` — mais uma rede", [
        ("docker network", "Departamento de redes."),
        ("connect", "**Conectar** um container que já está ligado."),
        ("rede-loja", "Primeiro: a **rede**."),
        ("visitante", "Depois: o **container**.")],
        out=["$ docker network connect rede-loja visitante", "$ docker exec visitante ping -c 2 banco",
             "64 bytes from 172.18.0.2: seq=0 ttl=64        # agora acha", "$ docker network disconnect rede-loja visitante",
             "$ docker exec visitante ping -c 2 banco", "ping: bad address 'banco'                     # saiu da rede"],
        side=["Não precisa parar nem recriar o container", "`disconnect` tira da rede, na mesma ordem: rede, container",
              "Erro comum: inverter a ordem"])
    d.figure("Depois do connect", "Um container pode estar em várias redes", F.duas_redes(),
             intro="O `visitante` não saiu da rede padrão: ele ganhou **mais uma** placa de rede, agora na `rede-loja`.")
    d.anatomy("Comando 7 · limpar", "`docker network rm` — apagando a rede", [
        ("docker network", "Departamento de redes."),
        ("rm", "**Remover**, como o `rm` do Linux."),
        ("rede-loja", "O nome da rede a apagar.")],
        out=["$ docker network rm rede-loja", "Error response from daemon: network rede-loja has active endpoints",
             "$ docker rm -f site banco visitante        # primeiro os containers", "$ docker network rm rede-loja",
             "rede-loja                                  # agora sim"],
        side=["Rede com container dentro **não** apaga", "Ordem da limpeza: containers, depois a rede",
              "`docker network prune` apaga de uma vez todas as redes sem uso"])
    d.table("Cola", "Os comandos `docker network` em uma tela", ["Comando", "Para que serve"], [
        ["`docker network ls`", "Ver quais redes existem"],
        ["`docker network create REDE`", "Criar uma rede (com nomes funcionando)"],
        ["`docker run --network REDE …`", "Subir o container já dentro da rede"],
        ["`docker network inspect REDE`", "Ver a faixa de IPs e quem está conectado"],
        ["`docker network connect REDE CONTAINER`", "Colocar um container ligado em mais uma rede"],
        ["`docker network disconnect REDE CONTAINER`", "Tirar o container da rede"],
        ["`docker network rm REDE` · `docker network prune`", "Apagar uma rede · apagar todas as sem uso"]],
        widths=[52, 48], size=13.5)
    d.bullets("Para saber mais", "Três detalhes para quem quer ir além", [
        "Dentro do container, o arquivo `/etc/resolv.conf` aponta para `127.0.0.11`: é o DNS do Docker",
        "`--network-alias apelido` dá um **segundo nome** ao container na rede (vários containers podem dividir o mesmo apelido)",
        "No modo `host` não existe `-p`: o container usa as portas do computador, e dois na mesma porta dão `address already in use`"])
    d.quote("!", "Redes, em uma frase", "Na rede que você cria, o nome do container é o endereço dele.",
            "Agora é com vocês: montar uma rede do zero e provar que ela funciona.")

    # ---------- EXERCÍCIO PRÁTICO ----------
    d.section("Prática", "A rede da cantina", "Só terminal: montar, testar e mostrar funcionando. Depois, Kahoot.",
              ["Exercício prático", "Em equipe", "Antes do Kahoot"])
    d.activity(EX, "Missão: a rede da cantina da escola",
               "A cantina vai receber pedidos pelo celular. Cada passo tem um resultado esperado: confira antes de seguir.",
               ["O `cardapio` é o site que os alunos acessam: **tem** porta para fora",
                "A `cozinha` recebe os pedidos: **não pode** ser acessada de fora",
                "O `curioso` é um container de fora da rede, tentando bisbilhotar",
                "No final, um **desafio sem roteiro**: o `caixa`",
                "Nada para escrever: a entrega é **mostrar funcionando**"],
               [("Imagens", "`alpine` e `nginx:alpine`"), ("Roteiro para copiar", "`lab-redes/exercicio_pratico.md`"),
                ("Permission denied?", "Use `sudo` antes de `docker`."),
                ("Tempo", "35 minutos")])
    d.steps(EX, "Parte 1 · Montar a rede da cantina", [
        ("Veja as redes que já existem e crie a da cantina",
         ["$ docker network ls", "$ docker network create rede-cantina", "$ docker network ls"],
         "Antes: `bridge`, `host` e `none`. Depois: aparece também a `rede-cantina`."),
        ("Suba a `cozinha` (**sem** `-p`) e o `cardapio` (**com** `-p`)",
         ["$ docker run -d --name cozinha --network rede-cantina nginx:alpine",
          "$ docker run -d --name cardapio --network rede-cantina \\", "    -p 8080:80 nginx:alpine", "$ docker ps"],
         "Os dois `Up`. Em PORTS: `cardapio` com `0.0.0.0:8080->80/tcp`; `cozinha` só com `80/tcp`."),
        ("O `cardapio` acha a `cozinha` pelo nome?", ["$ docker exec cardapio ping -c 2 cozinha"],
         "`PING cozinha (172.…)` e `2 packets received, 0% packet loss`."),
    ], size=0.97)
    d.steps(EX, "Parte 2 · Dentro da rede × fora da rede", [
        ("De dentro da rede, o `cardapio` busca a página da `cozinha`",
         ["$ docker exec cardapio wget -qO- http://cozinha | grep title"],
         "`<title>Welcome to nginx!</title>` — funcionou **sem** `-p` na cozinha."),
        ("De fora, abra o cardápio pelo computador", ["$ curl -s http://localhost:8080 | grep title"],
         "`<title>Welcome to nginx!</title>` (ou abra `localhost:8080` no navegador)."),
        ("Confira quem está na rede", ["$ docker network inspect rede-cantina | grep Name"],
         "Aparecem `rede-cantina`, `cozinha` e `cardapio`."),
    ], start=4)
    d.steps(EX, "Parte 3 · O curioso", [
        ("Suba o `curioso` sem dizer a rede e tente alcançar a cozinha",
         ["$ docker run -d --name curioso alpine sleep 3600", "$ docker exec curioso ping -c 2 cozinha"],
         "`ping: bad address 'cozinha'` — ele está na rede padrão."),
        ("Coloque o `curioso` na rede da cantina e teste de novo",
         ["$ docker network connect rede-cantina curioso", "$ docker exec curioso ping -c 2 cozinha"],
         "Agora o ping responde: `0% packet loss`."),
        ("Expulse o `curioso` da rede e teste mais uma vez",
         ["$ docker network disconnect rede-cantina curioso", "$ docker exec curioso ping -c 2 cozinha"],
         "Voltou o `ping: bad address 'cozinha'`."),
    ], start=7)
    d.table(f"Atividade · {EX}", "Desafio sem roteiro: o caixa", ["Teste que a equipe mostra ao professor", "✅ Resultado esperado"], [
        ["`docker exec cardapio ping -c 1 caixa`", "Funciona (`1 packets received`)"],
        ["`docker exec cardapio ping -c 1 cozinha`", "Continua funcionando"],
        ["`docker exec cozinha ping -c 1 caixa`", "`ping: bad address 'caixa'`"],
        ["`docker exec curioso ping -c 1 caixa`", "`ping: bad address 'caixa'`"]],
        intro="Crie o container `caixa` (alpine, `sleep 3600`) numa rede nova, a `rede-pagamento`. Só o `cardapio` pode falar com ele.",
        note="Dica: um container pode estar em duas redes ao mesmo tempo. Não recrie o `cardapio`.",
        widths=[52, 48])
    d.table("Se der errado", "Problemas comuns no laboratório", ["Apareceu", "Causa provável", "Correção"], [
        ["`bad address` onde devia funcionar", "Containers em redes diferentes, ou nome errado",
         "`docker network inspect REDE` e depois `connect`"],
        ["`container name \"…\" is already in use`", "Já existe um container com esse nome", "`docker rm -f NOME` e rode de novo"],
        ["`port is already allocated`", "Outro container já usa a porta 8080", "`docker ps` e `docker rm -f` no antigo"],
        ["`network … has active endpoints`", "Ainda há containers ligados na rede", "Remova os containers primeiro"],
        ["`permission denied … docker.sock`", "Usuário sem permissão no Docker", "`sudo` antes de `docker`"]],
        size=13, widths=[36, 32, 32])
    d.code(f"Atividade · {EX}", "Terminou? Mostre e depois limpe",
           ["$ docker rm -f cardapio cozinha curioso caixa", "$ docker network rm rede-cantina rede-pagamento",
            "$ docker network ls", "NETWORK ID     NAME     DRIVER   SCOPE", "3f1a9c0b2d11   bridge   bridge   local",
            "7c2e8d4f5a66   host     host     local", "9b0d1e2f3a77   none     null     local"],
           side=["**Entrega:** os 4 testes do desafio rodando na frente do professor",
                 "Só limpe depois de mostrar", "No fim, voltam a existir só as 3 redes padrão",
                 "Tudo limpo? Abra o Kahoot no celular"], pill="ATIVIDADE")

    # ---------- FECHAMENTO ----------
    d.quote("K", "Hora do Kahoot", "Kahoot de Redes: 20 questões sobre drivers, DNS embutido, isolamento e portas.",
            "Arquivo: kahoot-redes.md · paramos a cada 5 perguntas para comentar as respostas.")
    d.twocode("Fechando", "Viu quantos comandos foram necessários?",
              ("hoje: um comando por peça", ["$ docker network create rede-cantina", "$ docker run -d --name cozinha \\",
                "    --network rede-cantina nginx:alpine", "$ docker run -d --name cardapio \\",
                "    --network rede-cantina \\", "    -p 8080:80 nginx:alpine", "$ docker network create rede-pagamento",
                "$ docker run -d --name caixa ...", "$ docker network connect ..."], "term"),
              ("a seguir: docker-compose.yml", ["services:", "  cozinha:", "    image: nginx:alpine", "  cardapio:",
                "    image: nginx:alpine", "    ports:", "      - \"8080:80\"", "# + 1 comando: docker compose up -d"], "file"),
              note="E se fossem 10 containers? A seguir: Docker Compose.", size=12)
    d.end("Dúvidas?", "Por que usar redes, rede criada por você, nomes (DNS), isolamento e os comandos `docker network`.",
          ["Exercício: `lab-redes/exercicio_pratico.md`", "A seguir: Docker Compose"])
    return d
