# Quiz Kahoot: Revisão Geral para a AP2 — Gabarito e Perguntas

**Objetivo:** Revisão dinâmica pré-prova cobrindo Volumes, Dockerfile, Redes e Docker Compose.  
**Quantidade:** 25 questões com tempo e explicações.

---

| # | Tema | Pergunta | Opção 1 | Opção 2 | Opção 3 | Opção 4 | Correta | Tempo |
|---|---|---|---|---|---|---|:---:|:---:|
| 1 | Volumes | Em `docker run -v meus_dados:/app/data`, que tipo de volume está sendo usado? | Bind Mount | Named Volume | Volume anônimo | Diretório temporário | **2** | 20s |
| 2 | Volumes | Qual a principal diferença entre um Named Volume e um Bind Mount? | Named Volume fica restrito à memória RAM | No Bind Mount quem escolhe o caminho no host é o usuário | Named Volume apaga ao reiniciar a máquina | Bind Mount só funciona no Windows | **2** | 20s |
| 3 | Dockerfile | Qual a instrução usada para definir a imagem base de um container? | `START` | `BASE` | `FROM` | `SOURCE` | **3** | 20s |
| 4 | Dockerfile | Qual a diferença entre `RUN` e `CMD` no Dockerfile? | `RUN` roda no build da imagem; `CMD` roda ao iniciar o container | `RUN` é para Windows; `CMD` é para Linux | Não há diferença prática | `CMD` constrói as camadas da imagem | **1** | 30s |
| 5 | Dockerfile | Se você alterar um arquivo copiado no final do Dockerfile, o que acontece com as instruções anteriores no cache? | Todas são reexecutadas | Nenhuma é reaproveitada | As anteriores usam o cache e não são reexecutadas | O Docker acusa erro fatal | **3** | 30s |
| 6 | Dockerfile | Para que serve o arquivo `.dockerignore`? | Ignorar erros durante a inicialização do container | Evitar que arquivos desnecessários entrem no contexto de build | Proibir portas de rede | Apagar imagens antigas | **2** | 20s |
| 7 | Dockerfile | Qual instrução define o diretório de trabalho padrão para comandos subsequentes? | `CD` | `LOCATION` | `DIR` | `WORKDIR` | **4** | 20s |
| 8 | Redes | Em uma rede bridge criada pelo usuário, como um container acessa outro? | Somente por cabo serial | Pelo nome do container através do DNS embutido | Apenas por endereço IP público | Pelo ID da CPU | **2** | 20s |
| 9 | Redes | Qual o comando para inspecionar os containers conectados a uma rede chamada `app-net`? | `docker network inspect app-net` | `docker inspect --net app-net` | `docker net view app-net` | `docker network ping app-net` | **1** | 20s |
| 10 | Redes | Se dois containers estão na mesma rede bridge customizada, eles precisam de `-p` para conversar entre si? | Sim, sempre | Não, portas internas comunicam livremente | Somente se usarem protocolo UDP | Sim, na porta 443 | **2** | 20s |
| 11 | Compose | Qual é o formato de arquivo padrão lido pelo comando `docker compose up`? | JSON | XML | YAML (`docker-compose.yml`) | INI | **3** | 20s |
| 12 | Compose | No Docker Compose, como os serviços na mesma stack conseguem conversar entre si por padrão? | Não conseguem sem configurar roteador | O Compose cria automaticamente uma rede default compartilhada | É obrigatório usar `--network host` | Por Bluetooth | **2** | 20s |
| 13 | Compose | Qual comando derruba todos os containers da stack e remove as redes criadas? | `docker compose stop` | `docker compose down` | `docker compose kill` | `docker compose rm` | **2** | 20s |
| 14 | Compose | Qual comando derruba a stack E TAMBÉM apaga os volumes nomeados declarados nela? | `docker compose down -v` | `docker compose drop --all` | `docker compose clean` | `docker compose rm -f` | **1** | 20s |
| 15 | Compose | No `docker-compose.yml`, onde devem ser listados os volumes nomeados globais? | Dentro de cada serviço apenas | Na seção raiz `volumes:` no mesmo nível de `services:` | Em um arquivo separado chamado `volumes.txt` | Na flag `-v` do terminal | **2** | 30s |
| 16 | Compose | Para que serve o parâmetro `restart: always` em um serviço do Compose? | Reiniciar o container caso ele falhe ou o daemon reinicie | Compilar a imagem toda semana | Apagar o container após 1 hora | Desligar a máquina do professor | **1** | 20s |
| 17 | Compose | Como podemos ocultar senhas e chaves de API do arquivo `docker-compose.yml` que vai para o Git? | Escrever de trás para frente | Usar um arquivo `.env` e variáveis de ambiente `${VARIAVEL}` | Colocar tudo como comentário | Não é possível ocultar | **2** | 30s |
| 18 | Compose | A instrução `depends_on: - banco` garante que a aplicação só inicie quando o PostgreSQL estiver 100% pronto para aceitar conexões SQL? | Sim, com certeza absoluta | Não, garante apenas que o container do banco foi iniciado pelo Docker | Sim, o Compose testa o banco por dentro | Depende da velocidade do HD | **2** | 30s |
| 19 | Compose | O que podemos combinar com `depends_on` para esperar um banco de fato estar pronto para conexões? | `ping: true` | `healthcheck` com condição `service_healthy` | Um comando `sleep 100` | Reiniciar o computador | **2** | 30s |
| 20 | Dockerfile | Qual a melhor prática para otimizar o cache ao instalar dependências (ex: `package.json` ou `requirements.txt`)? | Copiar o código todo primeiro e depois as dependências | Copiar apenas o arquivo de dependências, rodar a instalação e só depois copiar o restante do código | Rodar `docker build --no-cache` toda vez | Nunca usar `COPY` | **2** | 30s |
| 21 | Dockerfile | O que faz a instrução `EXPOSE 3000`? | Abre a porta 3000 no roteador Wi-Fi | Documenta que a aplicação dentro do container escuta na porta 3000 | Mapeia automaticamente na porta 80 do host | Bloqueia a porta 3000 contra invasões | **2** | 20s |
| 22 | Compose | Como forçar o Docker Compose a reconstruir as imagens locais antes de subir a stack? | `docker compose up --build` | `docker compose rebuild` | `docker compose make` | `docker compose compile` | **1** | 20s |
| 23 | Volumes | Se você alterar um arquivo HTML na pasta do host apontada por um bind mount, quando a alteração fica visível no container? | Imediatamente, em tempo real | Só depois de rodar `docker build` | Só após reinstalar o Docker | Nunca | **1** | 20s |
| 24 | Redes | O que o comando `docker network prune` faz? | Exclui todas as redes que não estão em uso por nenhum container | Desconecta a internet do host | Bloqueia a porta 22 do SSH | Apaga as imagens de rede | **1** | 20s |
| 25 | Compose | Qual comando exibe os logs de um serviço específico chamado `api` em tempo real e de forma contínua? | `docker compose logs -f api` | `docker logs --tail api` | `docker compose cat api` | `docker read logs api` | **1** | 20s |
