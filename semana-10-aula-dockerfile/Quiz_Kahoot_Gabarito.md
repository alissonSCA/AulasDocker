# Quiz Kahoot: Dockerfile + revisão — Gabarito comentado

Uso do professor. Para comentar as respostas depois de cada pergunta (ou ao final).

**30 questões**: Dockerfile: 21, Volumes: 4, Docker básico: 3, Linux/SSH: 2.

| # | Tema | Pergunta | Resposta correta | Tempo |
|---|---|---|---|---|
| 1 | Dockerfile | O que é um Dockerfile? | **2) Um arquivo de texto com a receita para construir uma imagem** | 20s |
| 2 | Dockerfile | Qual é o nome padrão do arquivo que o docker build procura na pasta? | **2) Dockerfile** | 20s |
| 3 | Dockerfile | Qual instrução define a imagem base e normalmente é a primeira do Dockerfile? | **4) FROM** | 20s |
| 4 | Dockerfile | Em FROM nginx:alpine, o que é “alpine”? | **2) A tag (versão/variante) da imagem** | 20s |
| 5 | Dockerfile | Se você não informar a tag (ex.: FROM nginx), qual tag o Docker usa? | **4) latest** | 20s |
| 6 | Dockerfile | Quando a instrução RUN é executada? | **1) Uma vez, durante o docker build** | 20s |
| 7 | Dockerfile | Quando a instrução CMD é executada? | **2) Toda vez que um container dessa imagem inicia** | 20s |
| 8 | Dockerfile | Qual instrução leva o index.html do seu computador para dentro da imagem? | **1) COPY** | 20s |
| 9 | Dockerfile | COPY e ADD parecem iguais. Qual é a recomendação na prática? | **2) Preferir COPY; ADD só se precisar baixar URL ou extrair .tar** | 30s |
| 10 | Dockerfile | O que a instrução EXPOSE 80 faz? | **1) Documenta que a imagem escuta na porta 80** | 20s |
| 11 | Dockerfile | Para que serve WORKDIR /app? | **4) Definir /app como pasta de trabalho das instruções seguintes** | 20s |
| 12 | Dockerfile | ENV SAUDACAO="Olá" faz o quê? | **3) Cria uma variável de ambiente disponível nos containers** | 20s |
| 13 | Dockerfile | Em docker build -t meu-site:v1 . o que significa o ponto final? | **3) O contexto: a pasta com o Dockerfile e os arquivos** | 30s |
| 14 | Dockerfile | No docker build, para que serve a opção -t? | **3) Dar nome e tag à imagem** | 20s |
| 15 | Dockerfile | Qual comando lista as imagens que existem na sua máquina? | **4) docker images** | 20s |
| 16 | Dockerfile | Você editou o index.html DEPOIS do build. O site no container já rodando muda? | **1) Não: é preciso reconstruir a imagem e recriar o container** | 30s |
| 17 | Dockerfile | Cada instrução como RUN ou COPY no Dockerfile gera o quê na imagem? | **4) Uma nova camada** | 20s |
| 18 | Dockerfile | No cache de build, se a linha do COPY mudou, o que é refeito? | **3) Aquela linha e todas as abaixo dela** | 30s |
| 19 | Dockerfile | Boa prática de ordem no Dockerfile: | **1) O que muda pouco em cima, o que muda muito embaixo** | 30s |
| 20 | Dockerfile | Por que usar -y em RUN apt-get install -y curl? | **2) Ninguém está lá para responder “Y” durante o build** | 30s |
| 21 | Dockerfile | Para que serve o arquivo .dockerignore? | **3) Listar o que NÃO deve ir para o contexto do build** | 20s |
| 22 | Volumes | O que acontece com os dados da camada gravável quando o container é removido (docker rm)? | **4) São removidos junto com o container** | 20s |
| 23 | Volumes | No bind mount -v ~/site:/usr/share/nginx/html, quem escolhe a pasta no host? | **4) Você, que informa o caminho** | 20s |
| 24 | Volumes | Qual comando cria um named volume chamado dados? | **2) docker volume create dados** | 20s |
| 25 | Volumes | O site precisa guardar os uploads dos usuários. Onde guardar? | **3) Num volume** | 30s |
| 26 | Docker básico | Em docker run -p 8080:80, o que é o 8080? | **2) A porta no host (sua máquina)** | 20s |
| 27 | Docker básico | Qual flag do docker run deixa o container rodando em segundo plano? | **1) -d** | 20s |
| 28 | Docker básico | Qual comando mostra os containers em execução? | **1) docker ps** | 20s |
| 29 | Linux/SSH | No comando ssh aluno@192.168.0.10 -p 2201, o que é o 2201? | **1) A porta** | 20s |
| 30 | Linux/SSH | “permission denied” ao rodar docker ps sem sudo. Qual a causa mais provável? | **3) O usuário não está no grupo docker** | 30s |

## Explicações

**1. O que é um Dockerfile?**  
Resposta: 2) Um arquivo de texto com a receita para construir uma imagem. É só texto: instruções lidas de cima para baixo pelo docker build.

**2. Qual é o nome padrão do arquivo que o docker build procura na pasta?**  
Resposta: 2) Dockerfile. Exatamente “Dockerfile”, com D maiúsculo e sem extensão.

**3. Qual instrução define a imagem base e normalmente é a primeira do Dockerfile?**  
Resposta: 4) FROM. FROM escolhe o ponto de partida (ex.: nginx:alpine).

**4. Em FROM nginx:alpine, o que é “alpine”?**  
Resposta: 2) A tag (versão/variante) da imagem. nome:tag. A tag indica a versão/variante da imagem.

**5. Se você não informar a tag (ex.: FROM nginx), qual tag o Docker usa?**  
Resposta: 4) latest. Sem tag, vale :latest, que pode mudar sem aviso. Por isso é melhor fixar a tag.

**6. Quando a instrução RUN é executada?**  
Resposta: 1) Uma vez, durante o docker build. RUN roda no build e o resultado vira uma camada da imagem.

**7. Quando a instrução CMD é executada?**  
Resposta: 2) Toda vez que um container dessa imagem inicia. CMD é o comando padrão do container, executado a cada início.

**8. Qual instrução leva o index.html do seu computador para dentro da imagem?**  
Resposta: 1) COPY. COPY origem(host) destino(imagem).

**9. COPY e ADD parecem iguais. Qual é a recomendação na prática?**  
Resposta: 2) Preferir COPY; ADD só se precisar baixar URL ou extrair .tar. ADD tem funções extras (URL, .tar). COPY é mais simples e previsível.

**10. O que a instrução EXPOSE 80 faz?**  
Resposta: 1) Documenta que a imagem escuta na porta 80. EXPOSE só documenta. Quem publica de verdade é o -p no docker run.

**11. Para que serve WORKDIR /app?**  
Resposta: 4) Definir /app como pasta de trabalho das instruções seguintes. Funciona como um cd permanente (e cria a pasta se não existir).

**12. ENV SAUDACAO="Olá" faz o quê?**  
Resposta: 3) Cria uma variável de ambiente disponível nos containers. A variável fica disponível no build e em todo container da imagem.

**13. Em docker build -t meu-site:v1 . o que significa o ponto final?**  
Resposta: 3) O contexto: a pasta com o Dockerfile e os arquivos. O “.” é o contexto do build. Sem ele: “requires exactly 1 argument”.

**14. No docker build, para que serve a opção -t?**  
Resposta: 3) Dar nome e tag à imagem. -t nome:tag, por exemplo -t meu-site:v1.

**15. Qual comando lista as imagens que existem na sua máquina?**  
Resposta: 4) docker images. docker images (ou docker image ls). docker ps lista containers.

**16. Você editou o index.html DEPOIS do build. O site no container já rodando muda?**  
Resposta: 1) Não: é preciso reconstruir a imagem e recriar o container. O COPY tirou uma cópia no build. A imagem é somente leitura.

**17. Cada instrução como RUN ou COPY no Dockerfile gera o quê na imagem?**  
Resposta: 4) Uma nova camada. Imagens são pilhas de camadas, e o Docker guarda cada uma em cache.

**18. No cache de build, se a linha do COPY mudou, o que é refeito?**  
Resposta: 3) Aquela linha e todas as abaixo dela. Linhas antes da mudança vêm do cache (CACHED). Dali para baixo, tudo é refeito.

**19. Boa prática de ordem no Dockerfile:**  
Resposta: 1) O que muda pouco em cima, o que muda muito embaixo. Assim, editar o código não força reinstalar os pacotes.

**20. Por que usar -y em RUN apt-get install -y curl?**  
Resposta: 2) Ninguém está lá para responder “Y” durante o build. Sem -y o apt espera confirmação e o build falha.

**21. Para que serve o arquivo .dockerignore?**  
Resposta: 3) Listar o que NÃO deve ir para o contexto do build. Parecido com o .gitignore: deixa o build mais leve e evita vazar arquivos (.env, .git).

**22. O que acontece com os dados da camada gravável quando o container é removido (docker rm)?**  
Resposta: 4) São removidos junto com o container. A camada gravável é do container e some com ele.

**23. No bind mount -v ~/site:/usr/share/nginx/html, quem escolhe a pasta no host?**  
Resposta: 4) Você, que informa o caminho. Bind mount: você aponta um caminho do host.

**24. Qual comando cria um named volume chamado dados?**  
Resposta: 2) docker volume create dados. docker volume create dados. Depois: -v dados:/caminho.

**25. O site precisa guardar os uploads dos usuários. Onde guardar?**  
Resposta: 3) Num volume. O que a aplicação produz (dados) vai em volume. O que é a aplicação vai na imagem.

**26. Em docker run -p 8080:80, o que é o 8080?**  
Resposta: 2) A porta no host (sua máquina). -p host:container.

**27. Qual flag do docker run deixa o container rodando em segundo plano?**  
Resposta: 1) -d. -d = detached.

**28. Qual comando mostra os containers em execução?**  
Resposta: 1) docker ps. docker ps (com -a mostra também os parados).

**29. No comando ssh aluno@192.168.0.10 -p 2201, o que é o 2201?**  
Resposta: 1) A porta. -p define a porta do SSH.

**30. “permission denied” ao rodar docker ps sem sudo. Qual a causa mais provável?**  
Resposta: 3) O usuário não está no grupo docker. Sem estar no grupo docker, só com sudo dá para falar com o daemon.

## Como importar no Kahoot

1. Em kahoot.com, crie um novo kahoot (**Create → Kahoot**).
2. Escolha a opção de criar/importar a partir de um arquivo (PDF).
3. Envie o arquivo `Quiz_Kahoot_Dockerfile.pdf` (ou, se preferir, a planilha `Quiz_Kahoot_Dockerfile.xlsx`) e confira na pré-visualização se as 30 perguntas e as respostas corretas vieram iguais ao documento.
4. Revise o título, a imagem de capa e salve.
