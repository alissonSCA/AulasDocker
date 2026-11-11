# Avaliação Final da Disciplina (AP3) — Docker e DevOps
**Curso:** Técnico em Informática  
**Disciplina:** Docker e Administração de Sistemas  
**Professor:** Alisson Sampaio de Carvalho Alencar  
**Versão da Prova:** **VERSÃO A**  

---
**Nome do(a) Aluno(a):** ____________________________________________________________________  
**Data:** ____/____/________   **Turma:** _______________   **Nota:** _________ / 10,0  
---

### Instruções Gerais:
1. Esta prova é individual, sem consulta, contendo 10 questões técnicas valendo 1,0 ponto cada (total: 10,0 pontos).
2. Marque de forma clara sua opção. Questões com rasuras ou dupla marcação serão desconsideradas.
3. Duração: 80 minutos.

---

### Questão 01 (1,0 ponto)
Uma aplicação web foi conteinerizada com Docker Compose. O desenvolvedor precisa verificar se os containers continuam saudáveis e quanto de memória RAM e CPU cada um está consumindo neste exato instante. Qual comando nativo do Docker fornece essas métricas em tempo real no terminal?
- ( A ) `docker memory -v`
- ( B ) `docker stats`
- ( C ) `docker inspect --metrics`
- ( D ) `docker top --ram`

---

### Questão 02 (1,0 ponto)
Considere o seguinte `Dockerfile` construído para uma aplicação compilada:
```dockerfile
FROM golang:1.21-alpine AS compilador
WORKDIR /build
COPY . .
RUN CGO_ENABLED=0 go build -o meu-binario .

FROM alpine:3.19
WORKDIR /app
COPY --from=compilador /build/meu-binario /app/
USER 1000:1000
ENTRYPOINT ["/app/meu-binario"]
```
Sobre a estratégia arquitetural utilizada no Dockerfile acima:
- ( A ) A técnica é chamada de Multi-stage Build e garante que o compilador Go e o código-fonte original não estejam presentes na imagem final de produção.
- ( B ) O container resultante falhará, pois o Docker proíbe o uso de mais de uma instrução `FROM` em um mesmo arquivo.
- ( C ) A instrução `USER 1000:1000` concede privilégios de superusuário (root total) ao container.
- ( D ) Os arquivos do estágio `compilador` são mesclados na imagem final, tornando-a maior do que um build simples.

---

### Questão 03 (1,0 ponto)
Durante a operação de uma API em container, o processo foi encerrado repentinamente com o código de saída **`Exit Code: 137`**. Ao consultar o Docker com `docker inspect`, a propriedade `.State.OOMKilled` retornou `true`. O que causou essa falha?
- ( A ) A porta de rede foi bloqueada pelo firewall do roteador.
- ( B ) O container excedeu o limite de memória RAM estipulado e foi eliminado pelo mecanismo Out-Of-Memory Killer do kernel Linux.
- ( C ) Ocorreu um erro de sintaxe no arquivo de configuração do Nginx.
- ( D ) O disco rígido do host ficou 100% cheio de logs de texto.

---

### Questão 04 (1,0 ponto)
Em um ambiente corporativo com Docker Compose, deseja-se subir um proxy reverso (`proxy`), uma API (`api`) e um banco de dados (`db`). Por razões estritas de segurança da informação:
- O `proxy` deve acessar a `api`.
- A `api` deve acessar o `db`.
- O `db` **NUNCA** deve ter rota direta de rede para o `proxy` nem expor portas no host.

Como essa topologia de redes deve ser configurada no `docker-compose.yml`?
- ( A ) Usando apenas a rede padrão do Docker com `--network host`.
- ( B ) Criando duas redes distintas (ex: `frontend-net` e `backend-net`), onde o `proxy` conecta-se apenas à `frontend-net`, o `db` conecta-se apenas à `backend-net`, e a `api` conecta-se a **ambas** as redes.
- ( C ) Mapeando a porta do banco com `ports: - "5432:5432"` no host.
- ( D ) Utilizando a flag `isolate: true` dentro da imagem do banco.

---

### Questão 05 (1,0 ponto)
Qual é a boa prática recomendada para a instrução `USER` no `Dockerfile` antes de enviar uma imagem para o ambiente de produção?
- ( A ) Manter sempre o usuário `root` (UID 0), pois isso facilita a instalação de programas pelo usuário final.
- ( B ) Criar e utilizar um usuário de sistema sem privilégios administrativos (non-root), minimizando o risco de privilégios elevados no host em caso de invasão do container.
- ( C ) Atribuir permissão de `sudo` irrestrito sem senha para todos os scripts internos.
- ( D ) Não é possível alterar o usuário em containers baseados em Linux.

---

### Questão 06 (1,0 ponto)
Uma equipe de TI mantém um Container Registry privado corporativo escutando no endereço `registry.local:5000`. Qual sequência de comandos é necessária para taguear uma imagem local chamada `sistema:v1` e publicá-la com sucesso nesse repositório?
- ( A ) `docker tag sistema:v1 registry.local:5000/sistema:v1` seguido de `docker push registry.local:5000/sistema:v1`
- ( B ) `docker send sistema:v1 to registry.local:5000`
- ( C ) `docker publish --target registry.local:5000 sistema:v1`
- ( D ) `docker upload sistema:v1 http://registry.local:5000`

---

### Questão 07 (1,0 ponto)
Analise as duas formas de montagem de volumes no Docker:
1. `docker run -v /home/alisson/projeto/site:/usr/share/nginx/html nginx`
2. `docker run -v volume_dados:/var/lib/mysql mysql:8`

Sobre elas, é correto afirmar:
- ( A ) A forma 1 é um Named Volume e a forma 2 é um Bind Mount.
- ( B ) A forma 1 é um Bind Mount (caminho absoluto explícito do host) e a forma 2 é um Named Volume (gerenciado pelo Docker em sua pasta interna de volumes).
- ( C ) Ambas apagam todos os dados imediatamente após a finalização do container.
- ( D ) A forma 2 só funciona caso a pasta `volume_dados` já exista previamente criada no `/etc/`.

---

### Questão 08 (1,0 ponto)
Para que serve a instrução `HEALTHCHECK` configurada em um `Dockerfile` ou em um serviço do `docker-compose.yml`?
- ( A ) Para checar automaticamente se o computador possui vírus.
- ( B ) Para definir um teste periódico que verifica se o serviço interno está realmente operacional e apto a responder requisições, indo além da simples verificação de que o processo está vivo.
- ( C ) Para medir a temperatura da placa de vídeo do servidor.
- ( D ) Para atualizar o Linux do container automaticamente a cada hora.

---

### Questão 09 (1,0 ponto)
Qual comando lista todos os containers existentes na máquina, **inclusive aqueles que já foram finalizados ou falharam com erro**?
- ( A ) `docker ps`
- ( B ) `docker ps -a`
- ( C ) `docker show stopped`
- ( D ) `docker history -all`

---

### Questão 10 (1,0 ponto)
Por que o arquivo `.dockerignore` é uma peça essencial tanto para o desempenho do build quanto para a segurança da infraestrutura?
- ( A ) Porque ele impede que desenvolvedores usem senhas no terminal.
- ( B ) Porque evita a inclusão desnecessária de diretórios volumosos (ex: `node_modules`, `.git`) e de arquivos com segredos (ex: `.env`, chaves privadas SSH) no contexto enviado ao Docker Daemon durante o build.
- ( C ) Porque desabilita a rede do container em tempo de execução.
- ( D ) Porque traduz comandos Docker para Kubernetes de forma automática.
