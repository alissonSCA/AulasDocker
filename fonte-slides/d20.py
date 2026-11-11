from gen import Deck

FILE = "Slides_Semana_20_Avaliacao_Final"

def build():
    d = Deck("AP3 e encerramento", "Docker & Linux — Avaliação Final e Encerramento")
    d.cover("Técnico em Informática · Docker & Linux", "AP3 e encerramento",
            "A prova final — e um olhar para tudo o que construímos na disciplina",
            ["$ echo \"do primeiro ls até aqui...\"", "do primeiro ls até aqui...", "$ docker compose up -d",
             "# e vocês sabem o que cada linha faz"])
    d.section("AP3", "Avaliação Final",
              "Toda a disciplina: Linux/SSH, Volumes, Dockerfile, Redes, Compose, Multi-stage, Segurança, Registries e Troubleshooting.",
              ["Individual", "Sem consulta"])
    d.bullets("Regras da prova", "Antes de começar", [
        "Celulares desligados e guardados", "Sobre a mesa: caneta azul ou preta, lápis e borracha",
        "Versões A e B intercaladas", "10 questões de 1,0 ponto — questões abertas precisam de justificativa",
        "Dúvida de enunciado: levante a mão"])
    d.table("O que cai", "Conteúdo da AP3", ["Bloco", "Ideia central que você precisa dominar"], [
        ["Linux e SSH", "Navegar, editar, permissões, conectar por `ssh -p`"], ["Containers", "Imagem × container, ciclo de vida, `exec`, `logs`"],
        ["Volumes", "O que sobrevive a `rm`, `down`, `down -v`"], ["Dockerfile", "Camadas, cache, `.dockerignore`, `CMD`"],
        ["Redes e Compose", "DNS pelo nome, isolamento, `.env`, `healthcheck`"], ["Produção", "Multi-stage, `USER`, tags, registry, códigos de saída"]],
        widths=[24, 76])
    d.table("Estratégia", "Dicas por tipo de questão", ["Tipo", "Como atacar"], [
        ["Múltipla escolha", "Elimine as absurdas primeiro; desconfie de “sempre” e “nunca”"],
        ["Análise de Dockerfile", "Linha a linha: tag, ordem do cache, `RUN` juntos, `USER`, `CMD`"],
        ["Análise de YAML", "Indentação, `HOST:CONTAINER`, volumes na raiz, redes de cada serviço"],
        ["Diagnóstico", "Checklist: `ps -a` → `logs` → `inspect` → `stats` → rede"],
        ["Questão aberta", "Responda o quê e por quê. Um comando de exemplo vale ouro"]], widths=[26, 74])
    d.table("Cola permitida (na cabeça)", "Os comandos que mais aparecem", ["Situação", "Comando"], [
        ["Ver tudo, até os parados", "`docker ps -a`"], ["Ler o que a aplicação disse", "`docker logs <c>`"],
        ["Construir uma imagem", "`docker build -t nome:tag .`"], ["Subir a stack reconstruindo", "`docker compose up -d --build`"],
        ["Derrubar sem perder dados", "`docker compose down`"], ["Publicar num registry", "`docker tag` + `docker push`"]], widths=[45, 55])
    d.quote("✓", "Boa prova", "Respire. Leia a prova inteira primeiro. Comece pelo que você sabe.",
            "O professor avisa o início, a reta final e o fim da prova.")
    d.quote("⏱", "Reta final", "Hora de revisar.", "Confira as questões de código: indentação, portas HOST:CONTAINER e nomes de serviço.")
    d.quote("■", "Fim da prova", "Canetas na mesa. Provas viradas para baixo.", "O professor recolhe por fileira.")
    d.bullets("Resolução rápida", "As questões que mais geram dúvida", [
        "Por que `latest` não serve para produção", "O que `Exit 137` significa e como confirmar",
        "Por que um container na bridge padrão não acha o outro pelo nome",
        "Por que apagar arquivo em outro `RUN` não reduz a imagem", "Por que o banco do projeto não tem `ports`"],
        intro="Comentário no quadro das questões mais difíceis. A nota sai no sistema acadêmico.")
    d.section("Retrospectiva", "Encerramento", "De onde saímos e até onde chegamos.", ["Encerramento"])
    d.table("A disciplina", "Tudo em uma tabela", ["Módulo", "Vocês aprenderam a"], [
        ["Linux e SSH", "Usar o terminal e acessar máquinas remotas (Operação Nexus)"],
        ["Primeiros containers", "Rodar, inspecionar e gerenciar containers"],
        ["Persistência + AP1", "Guardar dados com bind mount e named volume"],
        ["Dockerfile", "Construir, versionar e otimizar imagens próprias"],
        ["Redes, Compose + AP2", "Orquestrar aplicações de várias camadas"],
        ["Produção + Projeto", "Multi-stage, segurança, registry, troubleshooting"]], widths=[30, 70])
    d.twocode("Antes e depois", "Da primeira aula até hoje",
              ("primeira aula", ["$ ls", "$ cd Documentos", "$ ssh team01@192.168.0.10 -p 2201"], "term"),
              ("projeto final", ["$ docker compose up -d --build", "✔ Container projeto-banco-1  Healthy",
                                 "✔ Container projeto-api-1    Started", "$ docker compose exec api id", "uid=100(app) gid=101(app)"], "term"),
              dark=True)
    d.cards("Competências", "O que você consegue fazer hoje",
            [("Empacotar", "Transformar uma aplicação numa imagem pequena, segura e versionada"),
             ("Orquestrar", "Descrever uma aplicação de várias camadas num único arquivo"),
             ("Sustentar", "Descobrir por que um container caiu e colocar de volta no ar")])
    d.bullets("Notas", "Como fecha a média", ["AP1", "AP2", "Projeto Integrador (banca)", "AP3"],
              note="Pesos e cálculo da média conforme o plano de ensino da disciplina.", dark=True)
    d.cards("Para onde ir", "Próximos passos no mercado",
            [("CI/CD", "GitHub Actions e GitLab CI: build e push da imagem a cada commit"),
             ("Kubernetes", "Orquestrar containers em vários servidores. O Compose é o primeiro degrau."),
             ("Nuvem", "AWS, Azure e Google Cloud rodam containers como serviço")])
    d.table("Carreira", "Onde Docker aparece nas vagas", ["Área", "Como usa containers"], [
        ["Desenvolvimento", "Ambiente igual para todo o time; `docker compose up` no primeiro dia"],
        ["Suporte / SysAdmin", "Manter serviços no ar, ler logs, diagnosticar falhas"],
        ["DevOps / SRE", "Pipelines, registries, monitoramento, deploy automatizado"],
        ["Segurança", "Imagens mínimas, non-root, varredura de vulnerabilidades"]], widths=[26, 74])
    d.bullets("Para continuar estudando", "Materiais gratuitos", [
        "Documentação oficial: docs.docker.com (seções Get started e Compose)",
        "Play with Docker: laboratório no navegador, sem instalar nada",
        "Este repositório: todos os slides, roteiros e gabaritos da disciplina",
        "Melhor exercício: conteinerizar um projeto seu de outra disciplina"], hl=(3,))
    d.cards("Devolutiva", "Contem para o professor",
            [("Continuar", "Qual aula ou atividade mais ajudou?"), ("Mudar", "O que poderia ser diferente na próxima turma?"),
             ("Sugestão", "Um tema que você gostaria de ter visto")],
            intro="Feedback rápido e anônimo, em papel, antes de sair.", dark=True)
    d.quote("★", "Para levar", "Funciona na minha máquina — e agora em qualquer outra também.", "Obrigado, turma.")
    d.end("Até a próxima!", "Prof. Alisson Alencar · Docker & DevOps · Curso Técnico em Informática",
          ["Notas finais no sistema acadêmico", "Dúvidas sobre notas: falar com o professor"])
    return d
