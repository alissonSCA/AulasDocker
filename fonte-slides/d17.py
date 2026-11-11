from gen import Deck

FILE = "Slides_Semana_17_MultiStage_Seguranca"
N = "Multi-stage"

def build():
    d = Deck("AP2 · Multi-stage e segurança", "Docker & Linux — AP2, Multi-stage e Segurança")
    d.cover("Técnico em Informática · Docker & Linux", "AP2 · Multi-stage e segurança",
            "Primeiro a prova. Depois: imagens de produção leves e sem root",
            ["$ docker images app-go", "REPOSITORY   TAG      SIZE", "app-go       pesada   ~800MB",
             "app-go       leve     ~15MB    # mesma aplicação!"])
    d.bullets("Roteiro", "O que vamos fazer", [
        "**Avaliação Periódica 2 (AP2)**",
        "Por que imagens de produção não podem carregar o compilador",
        "Multi-stage build: `FROM ... AS`, `COPY --from`",
        "O perigo de rodar como root e a instrução `USER`",
        "Tags fixas e `.dockerignore` como segurança",
        "**Atividade:** pesada × leve × `scratch`, e o desafio do Dockerfile inseguro"], hl=(0, 5))

    # ---------- AP2 ----------
    d.section("AP2", "Avaliação Periódica 2", "Volumes, Dockerfile, Redes e Docker Compose.", ["Avaliação", "Individual"])
    d.bullets("Regras da prova", "Antes de começar", [
        "Celulares desligados e guardados na mochila", "Sobre a mesa: só caneta, lápis e borracha",
        "Versões A e B intercaladas — não adianta olhar para o lado",
        "Respostas a caneta; questões abertas precisam de justificativa",
        "Dúvida de enunciado: levante a mão, o professor vai até você"])
    d.cards("Durante a prova", "Como administrar o tempo",
            [("Leia tudo primeiro", "Leia a prova inteira antes de responder."),
             ("Comece pelo que sabe", "Não trave numa questão. Volte nela depois."),
             ("Revise o código", "Em YAML e Dockerfile, confira indentação e portas `HOST:CONTAINER`.")], dark=True)
    d.quote("✓", "Boa prova", "Vocês já fizeram tudo isso com as próprias mãos. Confiem no que praticaram.",
            "O professor avisa o início e o fim da prova.")
    d.bullets("Depois da prova", "Gabarito comentado", [
        "Volumes: o que sobrevive a `rm`, `rm -v`, `down` e `down -v`",
        "Dockerfile: camadas, cache e o `daemon off;`", "Redes: DNS só em rede customizada",
        "Compose: indentação, `ports` e `depends_on`"],
        intro="Provas recolhidas. Vamos resolver juntos as questões que mais geraram dúvida.")

    # ---------- TEORIA ----------
    d.section("Teoria", "Multi-stage builds & hardening", "Imagens de produção profissionais: só o necessário, e sem poder de root.",
              ["Teórico-prática"])
    d.code("O problema", "O compilador vai junto para a produção",
           ["FROM golang:1.21          # SDK Go inteiro: ~800 MB", "WORKDIR /app", "COPY main.go .",
            "RUN go build -o servidor main.go", "EXPOSE 8080", "CMD [\"./servidor\"]       # roda como ROOT"],
           side=["Para rodar, só precisamos do binário `servidor` (~7 MB)", "Compilador, bibliotecas e ferramentas vão junto",
                 "Mais MB = deploy mais lento e mais coisas para um invasor usar"],
           btitle="exemplos/Dockerfile.tradicional", kind="file")
    d.cards("Analogia", "Obra × casa entregue",
            [("Estágio 1 — a obra (builder)", "Imagem grande, com compilador e ferramentas. Só existe durante o build."),
             ("Estágio 2 — a casa entregue", "Imagem pequena. Recebe só o resultado da obra: o binário.")],
            intro="Para construir uma casa você precisa de betoneira e andaime. Mas ninguém entrega a casa com a betoneira na sala.",
            dark=True, hl=1)
    d.code("Multi-stage", "Dois `FROM` no mesmo Dockerfile",
           ["# --- ESTÁGIO 1: a obra ---", "FROM golang:1.21-alpine AS builder", "WORKDIR /compilador", "COPY main.go .",
            "RUN CGO_ENABLED=0 go build -ldflags=\"-w -s\" -o servidor main.go", "",
            "# --- ESTÁGIO 2: a casa entregue ---", "FROM alpine:3.19", "WORKDIR /app",
            "COPY --from=builder /compilador/servidor /app/servidor", "CMD [\"./servidor\"]"],
           btitle="exemplos/Dockerfile.multistage (resumido)", kind="file",
           note="Só o último FROM vira a imagem final. Tudo do estágio builder é descartado.")
    d.table("Peça por peça", "O vocabulário do multi-stage", ["Instrução", "O que faz"], [
        ["`FROM imagem AS nome`", "Começa um estágio e dá um nome para ele"],
        ["`COPY --from=nome origem destino`", "Copia um arquivo de outro estágio, não do contexto"],
        ["`CGO_ENABLED=0`", "Gera binário estático: roda sem bibliotecas do sistema"],
        ["`-ldflags=\"-w -s\"`", "Remove informações de debug: binário menor"],
        ["`alpine` / `scratch` / `distroless`", "Bases mínimas para o estágio final"]], widths=[42, 58])
    d.quiz("Quanto a imagem diminui?", "Mesma aplicação Go. Uma imagem com o SDK inteiro, outra com multi-stage e `alpine`.",
           "Uns 30%", "Mais de 95%")
    d.code("Resposta: B", "Mais de 95% menor",
           ["$ docker images app-go", "REPOSITORY   TAG      SIZE", "app-go       pesada   ~800MB", "app-go       leve     ~15MB",
            "$ docker history app-go:leve   # cadê o compilador? sumiu"],
           side=["Mesmo programa, mesma resposta no `curl`", "Os números exatos variam com a versão das imagens",
                 "Vocês vão medir isso na atividade"])
    d.quiz("Quem é o usuário dentro de um container comum?", "Rodamos `id` dentro do container da imagem `app-go:pesada`.",
           "Um usuário comum", "root (uid=0)")
    d.cards("Resposta: B", "Root dentro do container é root no kernel",
            [("Se houver uma falha", "Um invasor que domina a aplicação já começa como root"),
             ("Container escape", "Falhas no kernel ou configurações erradas (`--privileged`, volumes) podem levar até o host"),
             ("Regra de ouro", "Aplicação não precisa de root para servir uma página. Tire esse poder dela.")],
            intro="Container não é máquina virtual: ele divide o mesmo kernel com o host.", hl=2)
    d.code("Hardening", "Criando e usando um usuário sem privilégios",
           ["FROM alpine:3.19", "RUN addgroup -S appgroup && adduser -S appuser -G appgroup", "WORKDIR /app",
            "COPY --from=builder /compilador/servidor /app/servidor", "RUN chown -R appuser:appgroup /app",
            "USER appuser                # daqui para baixo, sem root", "EXPOSE 8080", "CMD [\"./servidor\"]"],
           side=["`-S` cria usuário/grupo de sistema (sem senha, sem login)", "`USER` vale para o `CMD` e para as instruções seguintes",
                 "Portas abaixo de 1024 exigem root: por isso a 8080"],
           btitle="estágio final do Dockerfile.multistage", kind="file", dark=True, size=12)
    d.table("Segurança além do USER", "Mais três hábitos de produção", ["Hábito", "Ruim", "Bom"], [
        ["Tag fixa", "`FROM node:latest`", "`FROM node:20.11-alpine`"],
        ["Segredos fora", "`COPY . .` com `.env` na pasta", "`.dockerignore` com `.env`, `*.pem`, `.git`"],
        ["Senhas fora do Dockerfile", "`ENV DB_PASSWORD=123`", "`docker run -e` ou `.env` do Compose"],
        ["Imagem mínima", "Base com shell, compilador e ferramentas", "`alpine`, `distroless` ou `scratch`"]], widths=[24, 36, 40])

    # ---------- ATIVIDADE ----------
    d.section("Prática", "Pesada × leve × scratch", "Medir tamanho, provar quem roda como root e montar a menor imagem possível.",
              ["Atividade", "Em equipe"])
    d.activity(N, "Multi-stage e imagem não-root",
               "No computador da equipe, com a pasta `exemplos/` copiada para `~/multistage`.",
               ["Construir a imagem tradicional e medir", "Construir a multi-stage e comparar",
                "Provar que as duas respondem igual", "Descobrir quem roda o processo em cada uma",
                "Desafio: imagem a partir de `scratch`", "Desafio: refatorar um Dockerfile inseguro"],
               [("Imagens", "`golang:1.21`, `golang:1.21-alpine`, `alpine:3.19`"),
                ("Roteiro completo", "`roteiro_laboratorio_otimizacao.md`"),
                ("Guarde", "A imagem `app-go:leve` é usada na atividade de registry."),
                ("Permission denied?", "Use `sudo` antes de `docker`.")])
    d.steps(N, "Pesada × leve", [
        ("Construa a imagem tradicional",
         ["$ cd ~/multistage", "$ docker build -f Dockerfile.tradicional -t app-go:pesada .", "$ docker images app-go"],
         "`app-go:pesada` com **cerca de 800 MB**."),
        ("Construa a multi-stage", ["$ docker build -f Dockerfile.multistage -t app-go:leve .", "$ docker images app-go"],
         "`app-go:leve` com **cerca de 15 MB** — mais de 95% menor."),
        ("Compare as camadas", ["$ docker history app-go:leve"],
         "Nenhuma camada do Go: só `alpine`, `adduser`, `COPY --from=builder` e `USER appuser`."),
    ])
    d.steps(N, "Mesma resposta, usuários diferentes", [
        ("Rode as duas", ["$ docker run -d --name teste-pesada -p 8081:8080 app-go:pesada",
                          "$ docker run -d --name teste-leve -p 8082:8080 app-go:leve",
                          "$ curl http://localhost:8081", "$ curl http://localhost:8082"],
         "As duas respondem `🚀 Servidor Go compilado com Multi-stage Build!`"),
        ("Quem roda o processo?", ["$ docker exec teste-pesada id", "$ docker exec teste-leve id"],
         "Pesada: `uid=0(root)` → **inseguro**. Leve: `uid=100(appuser)` (≠ 0) → **seguro**."),
        ("Confira pelo `inspect`", ["$ docker inspect -f '[{{.Config.User}}]' app-go:pesada app-go:leve"],
         "`[]` (vazio = root) para a pesada e `[appuser]` para a leve."),
    ], start=4)
    d.code("Desafio 1", "Imagem a partir de `scratch`: complete as lacunas",
           ["FROM golang:1.21-alpine AS builder", "WORKDIR /src", "COPY main.go .",
            "RUN CGO_ENABLED=0 go build -ldflags=\"-w -s\" -o servidor main.go", "",
            "FROM ________", "COPY --from=________ /src/servidor /servidor", "USER 10001", "EXPOSE 8080", "CMD [\"________\"]"],
           side=["`scratch` é uma imagem **vazia**: sem shell, sem `ls`", "Sem `adduser`: o usuário vai pelo número",
                 "Construa como `app-go:scratch` e rode na porta 8083"],
           btitle="Dockerfile.scratch", kind="file", pill="ATIVIDADE")
    d.steps(N, "Desafio 1 — resultado esperado", [
        ("Construa e meça", ["$ docker build -f Dockerfile.scratch -t app-go:scratch .", "$ docker images app-go"],
         "`app-go:scratch` com **menos de 10 MB**, a menor das três."),
        ("Rode e teste", ["$ docker run -d --name teste-scratch -p 8083:8080 app-go:scratch", "$ curl http://localhost:8083"],
         "A mesma resposta das outras duas."),
        ("Tente entrar no container", ["$ docker exec teste-scratch sh"],
         "Falha: `executable file not found`. Não existe shell — um invasor também não tem."),
    ], start=7, intro="Lacunas: FROM scratch · COPY --from=builder · CMD [\"/servidor\"]")
    d.code("Desafio 2", "Refatore este Dockerfile inseguro",
           ["FROM golang:latest", "ENV API_KEY=chave-super-secreta", "WORKDIR /app", "COPY . .",
            "RUN go build -o servidor main.go", "EXPOSE 8080", "CMD [\"./servidor\"]"],
           side=["Encontre **5 problemas**", "Entregue uma versão multi-stage, non-root e com tag fixa",
                 "**Resultado esperado:** imagem < 20 MB, `id` ≠ 0 e `docker history` sem `API_KEY`"],
           btitle="Dockerfile.inseguro", kind="file", pill="ATIVIDADE")
    d.bullets("Gabarito do desafio 2", "Os 5 problemas", [
        "`golang:latest` → tag fixa (`golang:1.21-alpine`)",
        "`ENV API_KEY=...` → a chave fica gravada na imagem; passar em tempo de execução (`-e`)",
        "`COPY . .` sem `.dockerignore` → pode levar `.env`, `.git` e lixo",
        "Estágio único → compilador vai para produção; usar multi-stage",
        "Sem `USER` → roda como root; criar `appuser`"], dark=True)
    d.table("Entrega", "Tabela da equipe", ["Imagem", "Tamanho", "Usuário (`Config.User`)", "✅ Esperado"], [
        ["`app-go:pesada`", "", "", "~800 MB · vazio (root)"], ["`app-go:leve`", "", "", "~15 MB · `appuser`"],
        ["`app-go:scratch`", "", "", "< 10 MB · `10001`"]],
        note="Limpeza: docker rm -f teste-pesada teste-leve teste-scratch · docker rmi app-go:pesada app-go:scratch (guarde a leve)",
        widths=[22, 18, 26, 34])
    d.quote("!", "Multi-stage, em uma frase", "Construa com tudo, entregue só o necessário — e nunca como root.",
            "A seguir: distribuir essas imagens num registry e descobrir por que um container caiu.")
    d.end("Dúvidas?", "`FROM ... AS`, `COPY --from`, `USER`, tags fixas e `.dockerignore`.",
          ["Guarde a imagem `app-go:leve`: ela vai para o registry", "Notas da AP2: assim que corrigidas"])
    return d
