# Quiz Kahoot: Multi-Stage, Segurança e Registries — Gabarito e Perguntas

**Objetivo:** Fixação lúdica sobre técnicas avançadas de construção, segurança de containers e publicação de imagens.  
**Quantidade:** 20 questões completas.

---

| # | Tema | Pergunta | Opção 1 | Opção 2 | Opção 3 | Opção 4 | Correta | Tempo |
|---|---|---|---|---|---|---|:---:|:---:|
| 1 | Multi-stage | Qual é a principal vantagem da técnica de Multi-stage Build? | Aumentar o uso de memória swap | Gerar imagens finais muito menores e sem ferramentas de compilação | Duplicar o tempo de build | Obrigar o uso de Windows | **2** | 20s |
| 2 | Multi-stage | Como nomeamos um estágio intermediário de build no Dockerfile? | `STAGE builder` | `FROM golang:alpine AS builder` | `NAME: builder` | `STEP 1 = builder` | **2** | 20s |
| 3 | Multi-stage | Qual instrução copia um arquivo compilado do estágio `builder` para o estágio final? | `IMPORT builder /app` | `GET --from=builder /app` | `COPY --from=builder /app/bin /app/bin` | `FETCH builder:/app` | **3** | 30s |
| 4 | Multi-stage | O que acontece com os arquivos gerados no primeiro estágio que NÃO forem copiados com `COPY --from`? | Ficam escondidos na imagem final | São descartados e não ocupam espaço na imagem final | Vão para o pendrive do usuário | São enviados para a lixeira do Windows | **2** | 20s |
| 5 | Segurança | Por padrão, se nenhuma instrução `USER` for colocada no Dockerfile, como os processos rodam no container? | Como usuário convidado | Como usuário `root` (UID 0) | Como usuário `nobody` | Em modo somente-leitura | **2** | 20s |
| 6 | Segurança | Por que rodar containers corporativos como `root` é considerado um risco de segurança? | Porque gasta mais bateria | Porque em caso de escape do container, o invasor terá privilégios de root no host | Porque o container não consegue acessar a internet | Porque desativa o SSH | **2** | 30s |
| 7 | Segurança | Qual instrução no Dockerfile define o usuário que executará os comandos do container? | `ADMIN appuser` | `LOGIN appuser` | `USER appuser` | `AUTH appuser` | **3** | 20s |
| 8 | Segurança | Para que serve o arquivo `.dockerignore`? | Ignorar avisos de erro no terminal | Evitar que arquivos sensíveis (como `.env`, `.git`, chaves privadas) sejam enviados no contexto do build | Acelerar o download de músicas | Desativar o firewall do Linux | **2** | 20s |
| 9 | Registries | O que é o Docker Hub? | Um cabo de rede especial para Docker | O registro público padrão da comunidade para armazenamento e distribuição de imagens de containers | Um antivírus para containers | Um editor de texto concorrente do nano | **2** | 20s |
| 10 | Registries | Em uma imagem com o nome `minha-empresa/sistema-web:1.2.0`, o que representa o texto `1.2.0`? | O número de containers ativos | A tag de versionamento da imagem | O número da porta TCP | O IP do servidor | **2** | 20s |
| 11 | Registries | Por que a utilização da tag `:latest` em ambientes de produção é desencorajada? | Porque a imagem é apagada a cada 10 minutos | Porque `:latest` não garante imutabilidade e pode introduzir quebras inesperadas a cada novo build | Porque a tag `:latest` não suporta banco de dados | Porque deixa o container 50% mais lento | **2** | 30s |
| 12 | Registries | Qual comando autentica o terminal do usuário em um registro de imagens do Docker? | `docker auth` | `docker connect` | `docker login` | `docker signin` | **3** | 20s |
| 13 | Registries | Qual comando envia a imagem local já tagueada para o registro remoto? | `docker send` | `docker upload` | `docker push` | `docker transmit` | **3** | 20s |
| 14 | Registries | Para enviar uma imagem para um registry privado local na porta 5000, como a imagem deve ser tagueada? | `localhost:5000/meu-app:v1` | `meu-app:v1@5000` | `private//meu-app:v1` | `docker.io:5000/meu-app` | **1** | 30s |
| 15 | Segurança | Qual a vantagem de utilizar imagens base como `alpine` em vez de distribuições completas como `ubuntu`? | Alpine vem com todos os jogos instalados | Superfície de ataque reduzida, menos pacotes vulneráveis e tamanho muito menor | Alpine não precisa de memória RAM | Ubuntu não funciona com Docker | **2** | 20s |
| 16 | Registries | Qual imagem oficial do Docker Hub é frequentemente utilizada para subir um serviço de registry privado local? | `hub:latest` | `server:2` | `registry:2` | `docker-store:v1` | **3** | 20s |
| 17 | Multi-stage | O que é uma imagem `scratch` no ecossistema Docker? | Uma imagem com o sistema operacional Debian completo | Uma imagem vazia (tamanho zero), ideal para rodar binários estáticos | Um software de programação em blocos | Um container que trava de propósito | **2** | 20s |
| 18 | Segurança | Se você colocar `ENV SENHA_BANCO=123456` dentro do Dockerfile, essa senha pode ser lida por quem baixar a imagem? | Não, o Docker criptografa todas as variáveis de ambiente | Sim, qualquer usuário pode inspecionar o histórico e o JSON da imagem e ver a senha | Apenas o suporte do Docker tem acesso | Somente se a imagem for enviada por e-mail | **2** | 30s |
| 19 | Registries | Qual comando cria uma nova tag `usuario/app:2.0` a partir da imagem local `app:v1`? | `docker tag app:v1 usuario/app:2.0` | `docker rename app:v1 usuario/app:2.0` | `docker copy-tag app:v1 usuario/app:2.0` | `docker alias app:v1 usuario/app:2.0` | **1** | 20s |
| 20 | Segurança | Qual comando lista as camadas e comandos que deram origem a uma imagem local? | `docker trace <imagem>` | `docker history <imagem>` | `docker log <imagem>` | `docker steps <imagem>` | **2** | 20s |
