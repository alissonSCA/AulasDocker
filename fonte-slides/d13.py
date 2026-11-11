from gen import Deck

FILE = "Slides_Semana_13_Otimizacao_Build"
N = "Otimização"

def build():
    d = Deck("Boas práticas de build", "Docker & Linux — Boas Práticas de Build")
    d.cover("Técnico em Informática · Docker & Linux", "Boas práticas de build",
            "Imagens menores, builds mais rápidos e nenhum segredo dentro da imagem",
            ["$ docker images site", "REPOSITORY   TAG    SIZE", "site         ruim   ~300MB",
             "site         bom    ???      # quanto conseguimos cortar?"])
    d.bullets("Roteiro", "O que vamos fazer", [
        "Medir o peso de cada camada com `docker history`",
        "Juntar `RUN`, limpar o cache de pacotes e ordenar o Dockerfile para aproveitar o cache",
        "Entender o contexto de build e o arquivo `.dockerignore`",
        "**Atividade:** transformar um Dockerfile ruim em um otimizado, medindo cada ganho",
        "Tira-dúvidas de todo o bloco Dockerfile",
    ], hl=(3, 4))
    d.cards("Retomada", "Os 3 tropeços mais comuns até aqui",
            [("Esquecer o ponto", "`docker build -t app .` — o `.` final é o **contexto**. Sem ele, o build nem começa."),
             ("Editar e não reconstruir", "Mudou o `index.html`? A imagem não muda sozinha: build de novo e container novo."),
             ("Porta errada", "`EXPOSE 80` só documenta. Quem publica é o `-p 8080:80` no `docker run`.")],
            intro="Antes de seguir, os erros que mais apareceram na atividade de Dockerfile e no Kahoot.", hl=2)
    d.code("Relembrando", "Cada instrução vira uma camada",
           ["FROM nginx:alpine              # camada base (já vem pronta)",
            "COPY index.html /usr/share/nginx/html/",
            "COPY img/ /usr/share/nginx/html/img/",
            "EXPOSE 80                      # metadado, 0 bytes"],
           side=["A imagem é uma **pilha** de camadas somente leitura",
                 "`FROM` traz as camadas da imagem base",
                 "`RUN`, `COPY` e `ADD` criam camadas com arquivos",
                 "`EXPOSE`, `CMD`, `ENV` só gravam metadados (0 B)"],
           btitle="~/meu-app/Dockerfile", kind="file", dark=True)
    d.code("Ferramenta", "`docker history`: a nota fiscal da imagem",
           ["$ docker history meu-site:v2",
            "IMAGE        CREATED BY                                   SIZE",
            "a1b2c3d4e5   EXPOSE map[80/tcp:{}]                        0B",
            "<missing>    COPY img/ /usr/share/nginx/html/img/         41.2MB",
            "<missing>    COPY index.html /usr/share/nginx/html/       2.1kB",
            "<missing>    CMD [\"nginx\" \"-g\" \"daemon off;\"]           0B",
            "<missing>    ADD alpine-minirootfs.tar.gz /               7.8MB",
            "# leia de baixo (base) para cima (sua última instrução)"],
           intro="Mostra cada camada, o comando que a criou e quanto ela pesa.",
           note="`<missing>` não é erro: são camadas que vieram prontas da imagem base.")
    d.quiz("Se eu apagar um arquivo em outro `RUN`, a imagem diminui?",
           "Um Dockerfile baixa um arquivo de 100 MB em um `RUN` e apaga esse arquivo no `RUN` seguinte. Qual o tamanho final?",
           "Diminui — o arquivo foi apagado", "Continua com os 100 MB")
    d.twocode("Resposta: B", "Camada escrita não se apaga — só se esconde",
              ("Dockerfile ruim", ["FROM ubuntu:22.04", "RUN apt-get update", "RUN apt-get install -y curl",
                                   "RUN rm -rf /var/lib/apt/lists/*", "# 3 camadas; a lista do apt", "# continua guardada na 1ª"], "file"),
              ("Dockerfile bom", ["FROM ubuntu:22.04", "RUN apt-get update && \\", "    apt-get install -y curl && \\",
                                  "    rm -rf /var/lib/apt/lists/*", "# 1 camada; o lixo nunca", "# chegou a ser gravado"], "file"),
              note="Regra: baixar, usar e limpar no mesmo RUN, ligado com &&.")
    d.cards("Analogia", "Camadas são folhas transparentes empilhadas",
            [("Folha 1", "`apt-get update` desenha 40 MB de listas de pacotes"),
             ("Folha 2", "`rm -rf` pinta a área de branco por cima"),
             ("Resultado", "Você vê um espaço vazio, mas a pilha continua pesando os 40 MB")],
            intro="Cada `RUN` é uma folha nova por cima. Apagar algo numa folha de cima só cobre o desenho da folha de baixo.",
            dark=True, hl=2)
    d.bullets("Cache de build", "Como o Docker decide reaproveitar uma camada", [
        "Instrução igual e arquivos copiados iguais → usa o cache (`CACHED`)",
        "Mudou algo numa linha → aquela camada **e todas as de baixo** são refeitas",
        "Por isso a ordem importa: o que muda pouco vai em cima, o que muda muito vai embaixo",
        "O código da aplicação é o que mais muda — deve ser o último `COPY`"],
        intro="A cada build, o Docker compara instrução por instrução com o build anterior.", hl=(3,))
    d.twocode("Ordem das instruções", "Mesma imagem, tempos de build muito diferentes",
              ("Lento — reinstala tudo a cada mudança", ["FROM node:20-alpine", "WORKDIR /app",
                "COPY . .              # qualquer mudança...", "RUN npm install       # ...refaz isso", "CMD [\"node\", \"app.js\"]"], "file"),
              ("Rápido — dependências em cache", ["FROM node:20-alpine", "WORKDIR /app",
                "COPY package*.json ./ # muda raramente", "RUN npm install       # fica em cache",
                "COPY . .              # só o código muda", "CMD [\"node\", \"app.js\"]"], "file"), dark=True)
    d.code("Na prática", "Vendo o cache trabalhar",
           ["$ docker build -t meu-site:v3 .",
            "[+] Building 0.6s (8/8) FINISHED",
            " => CACHED [1/3] FROM docker.io/library/nginx:alpine",
            " => CACHED [2/3] COPY img/ /usr/share/nginx/html/img/",
            " => [3/3] COPY index.html /usr/share/nginx/html/   0.1s",
            "# só a última camada foi refeita: o index.html mudou"],
           side=["`CACHED` = camada reaproveitada", "O build cai de minutos para menos de 1 s",
                 "Para forçar tudo do zero: `--no-cache`"])
    d.bullets("Contexto de build", "O que o `.` do `docker build` realmente envia", [
        "Pasta com `.git`, vídeos, `node_modules` → build lento antes mesmo de começar",
        "`COPY . .` copia **tudo** do contexto para dentro da imagem",
        "Arquivos sensíveis no contexto (`.env`, chaves SSH) podem parar dentro da imagem",
        "Solução: dizer ao Docker o que **não** enviar"],
        intro="Antes de ler o Dockerfile, o Docker empacota a pasta inteira e envia para o daemon. Isso é o contexto.", hl=(2,))
    d.code("Higiene do build", "`.dockerignore`: o `.gitignore` do Docker",
           [".git                # controle de versão", ".env                # segredos: nunca na imagem", "*.pem",
            "id_rsa*", "node_modules        # dependências e lixo local", "*.log", "*.iso",
            "Dockerfile*         # o próprio Dockerfile não precisa ir", ".dockerignore"],
           side=["Fica na raiz do contexto, ao lado do Dockerfile", "Uma regra por linha, aceita `*` e `**`",
                 "Filtra **antes** de enviar: build mais rápido", "Primeira linha de defesa contra vazamento de senha"],
           btitle="~/meu-app/.dockerignore", kind="file", dark=True)
    d.table("Resumo", "Checklist de um Dockerfile bem feito", ["Prática", "Por quê"], [
        ["Imagem base pequena e com tag fixa (`nginx:1.27-alpine`)", "Menos MB e build reproduzível"],
        ["`RUN` relacionados juntos com `&&`", "Menos camadas, lixo não fica gravado"],
        ["Limpar cache no mesmo `RUN` (`rm -rf /var/lib/apt/lists/*`)", "Camada sem resto de instalação"],
        ["Dependências antes do código", "Cache reaproveitado a cada mudança"],
        ["`.dockerignore` na raiz", "Contexto leve e sem segredos"],
        ["`COPY` só do que precisa", "Imagem só com o necessário"]], widths=[58, 42])

    # ---------- ATIVIDADE ----------
    d.section("Prática", "Otimizando um Dockerfile",
              "Construir uma imagem ruim, medir os problemas e corrigir cada um.", ["Atividade", "Em equipe"])
    d.activity(N, "Da imagem ruim à imagem boa",
               "Cada equipe, no seu computador Linux com Docker, prova com números o efeito de cada boa prática.",
               ["Montar uma pasta com um site, um segredo (`.env`) e um arquivo grande (100 MB)",
                "Construir com um Dockerfile ruim e medir tamanho e camadas",
                "Provar que o segredo vazou e que o cache não funciona",
                "Construir com um Dockerfile otimizado e medir de novo",
                "Preencher a tabela de entrega"],
               [("Imagem usada", "`ubuntu:22.04`"),
                ("Roteiro completo", "`atividade_otimizacao_build.md`"),
                ("Permission denied?", "Se aparecer erro no `docker.sock`, use `sudo` antes de `docker`."),
                ("Entrega", "Tamanho das duas imagens, a diferença e as respostas das 2 perguntas finais")])
    d.steps(N, "Preparar e construir a versão ruim", [
        ("Crie a pasta e os arquivos",
         ["$ mkdir -p ~/atividade-build && cd ~/atividade-build",
          "$ echo '<h1>Site - versao 1</h1>' > index.html",
          "$ echo 'SENHA_BANCO=segredo123' > .env",
          "$ dd if=/dev/zero of=backup.iso bs=1M count=100"],
         "`ls -la` mostra `index.html`, `.env` e `backup.iso` com **100M**."),
        ("Crie o `Dockerfile.ruim` (próximo slide) e construa",
         ["$ docker build -f Dockerfile.ruim -t site:ruim .", "$ docker images site"],
         "`site:ruim` com **cerca de 300 MB** (o valor exato varia)."),
        ("Veja as camadas", ["$ docker history site:ruim"],
         "Uma camada `COPY` com **mais de 100 MB** (o `backup.iso` entrou) e um `RUN apt-get update` com dezenas de MB."),
    ])
    d.twocode("Atividade · Otimização", "Os dois Dockerfiles da atividade",
              ("Dockerfile.ruim", ["FROM ubuntu:22.04", "COPY . /var/www/html/", "RUN apt-get update",
                                   "RUN apt-get install -y nginx", "RUN apt-get install -y curl", "EXPOSE 80",
                                   "CMD [\"nginx\", \"-g\", \"daemon off;\"]"], "file"),
              ("Dockerfile.bom  (+ .dockerignore)", ["FROM ubuntu:22.04", "RUN apt-get update \\",
                " && apt-get install -y --no-install-recommends \\", "      nginx curl \\",
                " && rm -rf /var/lib/apt/lists/*", "COPY index.html /var/www/html/", "EXPOSE 80",
                "CMD [\"nginx\", \"-g\", \"daemon off;\"]"], "file"),
              note=".dockerignore com 4 linhas: .env · *.iso · Dockerfile* · .dockerignore")
    d.steps(N, "Provar os dois problemas da versão ruim", [
        ("O segredo foi parar dentro da imagem?", ["$ docker run --rm site:ruim cat /var/www/html/.env"],
         "Aparece `SENHA_BANCO=segredo123`. Quem baixar a imagem lê a senha."),
        ("Mude o site e reconstrua, medindo o tempo",
         ["$ echo '<h1>Site - versao 2</h1>' > index.html", "$ time docker build -f Dockerfile.ruim -t site:ruim ."],
         "Nenhum `RUN apt-get` aparece como `CACHED`: o `COPY` vem antes e invalida tudo abaixo dele."),
    ], start=4)
    d.steps(N, "Construir a versão boa e comparar", [
        ("Crie o `.dockerignore` e o `Dockerfile.bom` e construa",
         ["$ docker build -f Dockerfile.bom -t site:bom .", "$ docker images site"],
         "`site:bom` fica **pelo menos 100 MB menor** que `site:ruim`."),
        ("Confira o que entrou na imagem", ["$ docker run --rm site:bom ls -la /var/www/html/"],
         "Aparece `index.html`, mas **não** aparecem `.env` nem `backup.iso`."),
        ("Mude o site e reconstrua",
         ["$ echo '<h1>Site - versao 3</h1>' > index.html", "$ time docker build -f Dockerfile.bom -t site:bom ."],
         "O `RUN apt-get ...` aparece como **`CACHED`** e o build termina em poucos segundos."),
    ], start=6)
    d.steps(N, "Testar e entregar", [
        ("Suba o site otimizado", ["$ docker run -d --name site-bom -p 8080:80 site:bom", "$ curl http://localhost:8080"],
         "`<h1>Site - versao 3</h1>`"),
        ("Preencha a tabela: tamanho de `site:ruim`, de `site:bom` e a diferença; o `.env` aparece em `site:bom`?; o `RUN` ficou `CACHED`?",
         None, "Diferença de **100 MB ou mais**; `.env` **não** aparece; `RUN` **sim**, `CACHED`."),
        ("Responda: por que o `backup.iso` aumentou a imagem? Por que o `COPY` vem depois dos pacotes?", None,
         "Tudo que o `COPY` copia vira camada; o `COPY` por último deixa as camadas de pacotes no cache."),
        ("Limpe o ambiente", ["$ docker rm -f site-bom && docker rmi site:ruim site:bom"],
         "`docker images site` não lista mais nada."),
    ], start=9)
    d.quote("!", "Boas práticas, em uma frase",
            "Meça com docker history, limpe no mesmo RUN e deixe o que muda por último.",
            "A seguir: tira-dúvidas de todo o bloco Dockerfile.")

    # ---------- TIRA-DÚVIDAS ----------
    d.section("Revisão", "Atividade + tira-dúvidas", "Colocar todo o bloco Dockerfile em dia antes de Redes e Compose.",
              ["Atividade", "Tira-dúvidas"])
    d.cards("Escolha sua trilha", "Cada equipe começa de onde parou",
            [("Trilha A — Recuperação", "Não terminou as atividades anteriores de Dockerfile? Termine agora. **Pronto quando:** `docker images` lista as versões pedidas e o site abre no `curl`."),
             ("Trilha B — Refatoração", "Aplique o checklist ao Dockerfile do site da equipe. **Pronto quando:** a nova versão é menor e o `RUN` fica `CACHED` ao mudar só o HTML."),
             ("Trilha C — Desafio", "Imagem `alpine` com `curl` instalado em **um único** `RUN`. **Pronto quando:** `docker run --rm img curl --version` funciona e a imagem tem menos de 15 MB.")],
            intro="Ninguém fica parado e ninguém fica para trás.", hl=2)
    d.code("Gabarito da trilha C", "Uma camada, sem cache de pacotes",
           ["$ cat Dockerfile", "FROM alpine:3.19", "RUN apk add --no-cache curl", "CMD [\"curl\", \"--version\"]",
            "$ docker build -t curl-mini .", "$ docker run --rm curl-mini",
            "curl 8.x.x (x86_64-alpine-linux-musl) ...", "$ docker images curl-mini",
            "curl-mini   latest   ~13MB"],
           side=["`--no-cache` no `apk` = não guarda o índice de pacotes",
                 "Equivale ao `rm -rf /var/lib/apt/lists/*` do Ubuntu",
                 "O tamanho exato varia com a versão do Alpine"])
    d.table("Tira-dúvidas", "Dúvida 1 — `CMD` ou `ENTRYPOINT`?", ["", "CMD", "ENTRYPOINT"], [
        ["O que é", "Comando padrão do container", "Programa fixo do container"],
        ["`docker run img outro-comando`", "Substitui o `CMD` inteiro", "Vira argumento do `ENTRYPOINT`"],
        ["Quando usar", "Na maioria dos casos (nginx, apps web)", "Imagens que funcionam como um comando"],
        ["Juntos", "`CMD` vira os argumentos padrão", "`ENTRYPOINT [\"ping\"]` + `CMD [\"localhost\"]`"]],
        note="Prefira sempre a forma de lista: CMD [\"nginx\", \"-g\", \"daemon off;\"].", widths=[26, 34, 40])
    d.table("Tira-dúvidas", "Dúvida 2 — `COPY` ou `ADD`?", ["", "COPY", "ADD"], [
        ["Copia arquivos do contexto", "Sim", "Sim"],
        ["Extrai `.tar.gz` automaticamente", "Não", "Sim"],
        ["Baixa de uma URL", "Não", "Sim (não recomendado)"],
        ["Recomendação", "Use por padrão — faz só o que diz", "Só quando precisar extrair um `.tar`"]], widths=[36, 32, 32])
    d.table("Tira-dúvidas", "Dúvida 3 — erros de build que mais aparecem", ["Mensagem", "O que significa", "Como resolver"], [
        ["`failed to read dockerfile`", "Não há Dockerfile na pasta", "Rode o build na pasta certa ou use `-f`"],
        ["`COPY failed: ... not found`", "Arquivo fora do contexto ou nome errado", "Confira com `ls` e o `.dockerignore`"],
        ["`pull access denied`", "Nome ou tag da imagem base errados", "Confira a tag no Docker Hub"],
        ["`port is already allocated`", "Já existe container na mesma porta", "`docker rm -f` no antigo ou outra porta"],
        ["`permission denied ... docker.sock`", "Usuário fora do grupo `docker`", "Use `sudo` ou entre no grupo `docker`"]],
        size=13, widths=[33, 33, 34])
    d.bullets("Tira-dúvidas aberto", "Agora é a vez de vocês", [
        "Qual a diferença entre imagem e container, mesmo?",
        "Por que meu site não mudou depois que editei o arquivo?",
        "Preciso apagar a imagem antiga antes de criar a nova versão?",
        "O que acontece com o container quando eu apago a imagem dele?",
        "Nenhuma dúvida é básica demais — a prova vai cobrar tudo isso"],
        intro="Cada equipe traz uma dúvida anotada. Perguntas que costumam aparecer:", hl=(4,))
    d.end("Dúvidas?", "Camadas, cache, contexto e `.dockerignore` — a base para tudo o que vem a seguir.",
          ["A seguir: como containers conversam entre si (Redes)",
           "Roteiro da atividade: `atividade_otimizacao_build.md`"])
    return d
