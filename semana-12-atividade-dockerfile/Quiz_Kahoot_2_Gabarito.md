# Quiz Kahoot 2: Dockerfile na prática — Gabarito comentado

Uso do professor. Para comentar as respostas depois de cada pergunta (ou ao final).

**33 questões**: Instruções: 13, Build e imagens: 10, Cache e boas práticas: 8, Imagem × volume: 2.

| # | Tema | Pergunta | Resposta correta | Tempo |
|---|---|---|---|---|
| 1 | Instruções | Qual instrução você usaria para instalar o pacote curl dentro da imagem? | **4) RUN** | 20s |
| 2 | Instruções | Qual destas linhas é um comentário em um Dockerfile? | **4) # instala o nginx** | 20s |
| 3 | Instruções | Qual destas NÃO é uma instrução de Dockerfile? | **2) START** | 20s |
| 4 | Instruções | Um Dockerfile tem dois CMD. Qual deles vale? | **4) Só o último** | 20s |
| 5 | Instruções | Depois de WORKDIR /app, para onde COPY . . leva os arquivos? | **1) Para /app, dentro da imagem** | 20s |
| 6 | Instruções | Em COPY . . o que é o PRIMEIRO ponto? | **3) A pasta do contexto do build, no host** | 30s |
| 7 | Instruções | WORKDIR /app, mas a pasta /app não existe na imagem base. O que acontece? | **2) O Docker cria a pasta /app** | 20s |
| 8 | Instruções | O Dockerfile tem ENV PORTA=3000. Como esse valor aparece no container? | **4) Como a variável de ambiente PORTA** | 30s |
| 9 | Instruções | Além de copiar, qual instrução também descompacta um .tar local automaticamente? | **3) ADD** | 20s |
| 10 | Instruções | Qual é o formato preferido para escrever o CMD? | **1) CMD ["nginx", "-g", "daemon off;"]** | 30s |
| 11 | Instruções | Você roda docker run minha-img:v1 bash. O que acontece com o CMD da imagem? | **4) É substituído pelo bash** | 30s |
| 12 | Instruções | Qual a principal diferença entre ENTRYPOINT e CMD? | **1) ENTRYPOINT é fixo; o CMD pode ser trocado no docker run** | 30s |
| 13 | Instruções | Depois de EXPOSE 80, o que liga a porta 8080 do host à 80 do container? | **3) O -p 8080:80 no docker run** | 30s |
| 14 | Build e imagens | Em docker build -t loja:v2 . qual é a TAG da imagem? | **1) v2** | 20s |
| 15 | Build e imagens | Qual a ordem certa para colocar uma imagem própria no ar? | **3) Escrever o Dockerfile → docker build → docker run** | 20s |
| 16 | Build e imagens | Quando a imagem do FROM é baixada, se ainda não existe na máquina? | **2) Durante o docker build** | 30s |
| 17 | Build e imagens | O build mostrou “requires exactly 1 argument”. O que provavelmente faltou? | **2) O ponto (.) do contexto no final** | 30s |
| 18 | Build e imagens | O build diz que não encontrou o index.html no COPY. Causa mais provável: | **4) O arquivo não está na pasta do contexto do build** | 30s |
| 19 | Build e imagens | Você criou loja:v2. O que acontece com a imagem loja:v1? | **2) Continua existindo até você removê-la** | 30s |
| 20 | Build e imagens | Um container roda a v1. Você construiu a v2. O container passa a usar a v2? | **3) Não: é preciso recriar o container com a v2** | 30s |
| 21 | Build e imagens | Qual comando remove uma IMAGEM (e não um container)? | **1) docker rmi loja:v1** | 20s |
| 22 | Build e imagens | Qual comando mostra as camadas de uma imagem e as instruções que as criaram? | **1) docker history loja:v1** | 20s |
| 23 | Build e imagens | Qual comando lista as variáveis de ambiente dentro do container meusite? | **3) docker exec meusite env** | 30s |
| 24 | Cache e boas práticas | Você rodou docker build duas vezes sem mudar nada. O que acontece na 2ª? | **4) Tudo vem do cache (CACHED) e termina rápido** | 30s |
| 25 | Cache e boas práticas | Você mudou só a linha FROM. O que o próximo build refaz? | **4) Todas as linhas** | 30s |
| 26 | Cache e boas práticas | Para aproveitar o cache, onde deve ficar o RUN que instala as bibliotecas? | **2) Antes do COPY do código** | 30s |
| 27 | Cache e boas práticas | Por que juntar comandos com && em um único RUN? | **3) Menos camadas e uma imagem menor** | 20s |
| 28 | Cache e boas práticas | Qual imagem base costuma gerar uma imagem final MENOR para um site? | **3) nginx:alpine** | 30s |
| 29 | Cache e boas práticas | Em FROM python:3.12-slim, o que o “-slim” indica? | **2) Uma variante enxuta da imagem** | 20s |
| 30 | Cache e boas práticas | Por que não colocar uma senha em ENV no Dockerfile? | **1) Ela fica gravada na imagem e quem tiver a imagem lê** | 30s |
| 31 | Cache e boas práticas | Qual destes arquivos normalmente vai no .dockerignore? | **1) O .env com senhas** | 20s |
| 32 | Imagem × volume | Qual é a regra de bolso imagem × volume? | **2) A aplicação vai na imagem; o que ela produz, no volume** | 30s |
| 33 | Imagem × volume | Você edita um arquivo de um bind mount. Quando o container vê a mudança? | **1) Na hora, sem reconstruir nada** | 20s |

## Explicações

**1. Qual instrução você usaria para instalar o pacote curl dentro da imagem?**  
Resposta: 4) RUN. RUN roda comandos no build, como apt-get install -y curl.

**2. Qual destas linhas é um comentário em um Dockerfile?**  
Resposta: 4) # instala o nginx. Linhas que começam com # são ignoradas pelo Docker.

**3. Qual destas NÃO é uma instrução de Dockerfile?**  
Resposta: 2) START. Não existe START. O que roda ao iniciar é o CMD (ou o ENTRYPOINT).

**4. Um Dockerfile tem dois CMD. Qual deles vale?**  
Resposta: 4) Só o último. Só o último CMD do arquivo tem efeito.

**5. Depois de WORKDIR /app, para onde COPY . . leva os arquivos?**  
Resposta: 1) Para /app, dentro da imagem. O segundo ponto é o diretório atual da imagem, ou seja, o WORKDIR.

**6. Em COPY . . o que é o PRIMEIRO ponto?**  
Resposta: 3) A pasta do contexto do build, no host. Origem = contexto (host). Destino = diretório atual da imagem.

**7. WORKDIR /app, mas a pasta /app não existe na imagem base. O que acontece?**  
Resposta: 2) O Docker cria a pasta /app. WORKDIR cria a pasta se ela não existir.

**8. O Dockerfile tem ENV PORTA=3000. Como esse valor aparece no container?**  
Resposta: 4) Como a variável de ambiente PORTA. Variáveis de ENV ficam disponíveis no build e em todo container da imagem.

**9. Além de copiar, qual instrução também descompacta um .tar local automaticamente?**  
Resposta: 3) ADD. ADD faz o que o COPY faz e mais (URL, .tar). Na dúvida, prefira COPY.

**10. Qual é o formato preferido para escrever o CMD?**  
Resposta: 1) CMD ["nginx", "-g", "daemon off;"]. O formato de lista (exec), entre colchetes e com aspas duplas.

**11. Você roda docker run minha-img:v1 bash. O que acontece com o CMD da imagem?**  
Resposta: 4) É substituído pelo bash. Um comando no final do docker run troca o CMD.

**12. Qual a principal diferença entre ENTRYPOINT e CMD?**  
Resposta: 1) ENTRYPOINT é fixo; o CMD pode ser trocado no docker run. Os dois rodam ao iniciar, mas o ENTRYPOINT não é trocado por um comando no docker run.

**13. Depois de EXPOSE 80, o que liga a porta 8080 do host à 80 do container?**  
Resposta: 3) O -p 8080:80 no docker run. EXPOSE documenta; quem publica é o -p host:container.

**14. Em docker build -t loja:v2 . qual é a TAG da imagem?**  
Resposta: 1) v2. nome:tag. O nome é loja; a tag é v2.

**15. Qual a ordem certa para colocar uma imagem própria no ar?**  
Resposta: 3) Escrever o Dockerfile → docker build → docker run. Receita → prato pronto (imagem) → prato servido (container).

**16. Quando a imagem do FROM é baixada, se ainda não existe na máquina?**  
Resposta: 2) Durante o docker build. O build baixa a imagem base automaticamente do Docker Hub.

**17. O build mostrou “requires exactly 1 argument”. O que provavelmente faltou?**  
Resposta: 2) O ponto (.) do contexto no final. docker build -t nome:tag .  ← o ponto é o contexto.

**18. O build diz que não encontrou o index.html no COPY. Causa mais provável:**  
Resposta: 4) O arquivo não está na pasta do contexto do build. O COPY só enxerga o que está dentro do contexto (a pasta do ponto).

**19. Você criou loja:v2. O que acontece com a imagem loja:v1?**  
Resposta: 2) Continua existindo até você removê-la. Cada tag é uma imagem. docker images mostra as duas.

**20. Um container roda a v1. Você construiu a v2. O container passa a usar a v2?**  
Resposta: 3) Não: é preciso recriar o container com a v2. O container foi criado a partir da v1. Remova-o e rode um novo com a v2.

**21. Qual comando remove uma IMAGEM (e não um container)?**  
Resposta: 1) docker rmi loja:v1. rmi = remove image. docker rm remove containers.

**22. Qual comando mostra as camadas de uma imagem e as instruções que as criaram?**  
Resposta: 1) docker history loja:v1. docker history lista as camadas da imagem.

**23. Qual comando lista as variáveis de ambiente dentro do container meusite?**  
Resposta: 3) docker exec meusite env. docker exec roda um comando dentro de um container que já está rodando.

**24. Você rodou docker build duas vezes sem mudar nada. O que acontece na 2ª?**  
Resposta: 4) Tudo vem do cache (CACHED) e termina rápido. Nada mudou, então todas as camadas são reaproveitadas.

**25. Você mudou só a linha FROM. O que o próximo build refaz?**  
Resposta: 4) Todas as linhas. Tudo abaixo da primeira linha alterada é refeito. O FROM é a primeira.

**26. Para aproveitar o cache, onde deve ficar o RUN que instala as bibliotecas?**  
Resposta: 2) Antes do COPY do código. Assim, mudar o código não força reinstalar tudo.

**27. Por que juntar comandos com && em um único RUN?**  
Resposta: 3) Menos camadas e uma imagem menor. Ex.: RUN apt-get update && apt-get install -y curl.

**28. Qual imagem base costuma gerar uma imagem final MENOR para um site?**  
Resposta: 3) nginx:alpine. Imagens alpine e -slim são enxutas.

**29. Em FROM python:3.12-slim, o que o “-slim” indica?**  
Resposta: 2) Uma variante enxuta da imagem. slim = variante menor, com menos pacotes.

**30. Por que não colocar uma senha em ENV no Dockerfile?**  
Resposta: 1) Ela fica gravada na imagem e quem tiver a imagem lê. Tudo que está no Dockerfile vira parte da imagem.

**31. Qual destes arquivos normalmente vai no .dockerignore?**  
Resposta: 1) O .env com senhas. Segredos, .git, logs e node_modules não devem entrar no contexto do build.

**32. Qual é a regra de bolso imagem × volume?**  
Resposta: 2) A aplicação vai na imagem; o que ela produz, no volume. Código e arquivos do site na imagem; banco, uploads e logs no volume.

**33. Você edita um arquivo de um bind mount. Quando o container vê a mudança?**  
Resposta: 1) Na hora, sem reconstruir nada. Bind mount é a mesma pasta vista dos dois lados. Na imagem, só com novo build.

## Como importar no Kahoot

1. Em kahoot.com, crie um novo kahoot (**Create → Kahoot**).
2. Escolha a opção de criar/importar a partir de um arquivo (PDF).
3. Envie o arquivo `Quiz_Kahoot_Dockerfile_2.pdf` (ou, se preferir, a planilha `Quiz_Kahoot_Dockerfile_2.xlsx`) e confira na pré-visualização se as 33 perguntas e as respostas corretas vieram iguais ao documento.
4. Revise o título, a imagem de capa e salve.
