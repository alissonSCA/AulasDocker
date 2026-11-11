# Avaliação Periódica 2 (AP2) — Docker e Orquestração
**Curso:** Técnico em Informática  
**Disciplina:** Docker e Administração de Sistemas  
**Professor:** Alisson Sampaio de Carvalho Alencar  
**Versão da Prova:** **VERSÃO A**  

---
**Nome do(a) Aluno(a):** ____________________________________________________________________  
**Data:** ____/____/________   **Turma:** _______________   **Nota:** _________ / 10,0  
---

### Instruções Gerais:
1. Esta prova contém 10 questões objetivas e de análise técnica, cada uma valendo 1,0 ponto.
2. A prova é individual e sem consulta a livros, cadernos, celulares ou colegas.
3. Marque de forma clara a alternativa escolhida. Questões rasuradas ou com dupla marcação serão anuladas.
4. Duração: 80 minutos.

---

### Questão 01 (1,0 ponto)
Considere o comando executado no terminal Linux:
`docker run -d --name app-banco -v pg_dados:/var/lib/postgresql/data -p 5432:5432 postgres:15`
Sobre a opção `-v pg_dados:/var/lib/postgresql/data`, assinale a alternativa correta:
- ( A ) Trata-se de um Bind Mount apontando para a pasta local `/pg_dados` no diretório do usuário.
- ( B ) Trata-se de um Named Volume gerenciado pelo Docker em `/var/lib/docker/volumes/`, garantindo que os dados persistam mesmo se o container for destruído.
- ( C ) O volume é apagado automaticamente assim que o container `app-banco` parar de executar.
- ( D ) O comando resultará em erro, pois o Docker exige que todo volume seja obrigatoriamente um caminho absoluto iniciado por `/`.

---

### Questão 02 (1,0 ponto)
Observe o trecho de um `Dockerfile` abaixo:
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "main.py"]
```
Por que a instrução `COPY requirements.txt .` e a instalação dos pacotes foram inseridas **antes** de `COPY . .`?
- ( A ) Porque o Python não consegue rodar se o arquivo `requirements.txt` for copiado junto com os outros arquivos.
- ( B ) Para aproveitar o cache de camadas do Docker: se apenas o código-fonte mudar em `COPY . .`, as dependências não precisarão ser baixadas novamente no build.
- ( C ) Porque a instrução `COPY . .` apaga todos os arquivos criados pela instrução anterior.
- ( D ) Para permitir que o container seja executado em segundo plano automaticamente com `-d`.

---

### Questão 03 (1,0 ponto)
Um desenvolvedor precisa conectar dois containers: `api-service` e `db-service`. Ele executou:
1. `docker network create rede-producao`
2. `docker run -d --name db-service --network rede-producao postgres:15`
3. `docker run -d --name api-service --network rede-producao minha-api:v1`
Como o container `api-service` deve configurar sua string de conexão para alcançar o banco de dados?
- ( A ) Deve obrigatoriamente usar o IP público do host na internet.
- ( B ) Deve usar o hostname `db-service`, que será resolvido diretamente pelo DNS embutido do Docker.
- ( C ) Deve usar o endereço estático `127.0.0.1` e a porta 5432.
- ( D ) A conexão é impossível sem publicar a porta com `-p 5432:5432` no container `db-service`.

---

### Questão 04 (1,0 ponto)
Qual é o comportamento da rede bridge PADRÃO (`bridge`) do Docker em comparação a uma rede bridge CUSTOMIZADA (criada via `docker network create`)?
- ( A ) A bridge padrão possui resolução de nomes por DNS nativo entre containers; a customizada não possui.
- ( B ) A bridge customizada permite a resolução automática de nomes de containers via DNS embutido, enquanto a bridge padrão exige IP direto.
- ( C ) Ambas funcionam exatamente de forma idêntica em todos os aspectos de DNS e roteamento.
- ( D ) A bridge customizada desativa o firewall do host e compartilha as interfaces físicas sem isolamento.

---

### Questão 05 (1,0 ponto)
Analise o arquivo `docker-compose.yml` a seguir:
```yaml
services:
  web:
    image: nginx:alpine
    ports:
      - "8080:80"
    volumes:
      - ./site:/usr/share/nginx/html
```
Ao executar `docker compose up -d` nesta pasta, qual volume está sendo utilizado pelo serviço `web`?
- ( A ) Um Named Volume criado automaticamente dentro do Docker.
- ( B ) Um Bind Mount mapeando a pasta `./site` da máquina host para `/usr/share/nginx/html` no container.
- ( C ) Um volume anônimo gravado na memória RAM.
- ( D ) Uma imagem somente leitura sem persistência.

---

### Questão 06 (1,0 ponto)
Em um projeto com múltiplos microsserviços gerenciados por Docker Compose, qual comando deve ser executado para parar e remover completamente os containers e as redes da stack, **mas preservando os volumes nomeados** com os dados salvos?
- ( A ) `docker compose down -v`
- ( B ) `docker compose down`
- ( C ) `docker compose stop --purge`
- ( D ) `docker compose rm -f --volumes`

---

### Questão 07 (1,0 ponto)
No arquivo `Dockerfile`, qual é a diferença crucial entre as instruções `RUN` e `CMD`?
- ( A ) `RUN` define o comando executado no momento da inicialização do container; `CMD` roda apenas durante a compilação da imagem.
- ( B ) `RUN` executa comandos e grava o resultado como uma camada permanente na imagem durante o build; `CMD` define o comando padrão executado ao iniciar o container.
- ( C ) `RUN` só pode ser usado uma vez no Dockerfile inteiro; `CMD` pode ser repetido em todas as linhas.
- ( D ) Não há diferença técnica entre as duas instruções, sendo apenas uma questão de preferência de escrita.

---

### Questão 08 (1,0 ponto)
Observe a declaração abaixo em um `docker-compose.yml`:
```yaml
services:
  backend:
    image: minha-api:v1
    depends_on:
      - banco
  banco:
    image: postgres:15
```
O que a diretiva `depends_on: - banco` garante com precisão?
- ( A ) Garante que o PostgreSQL já inicializou todas as tabelas e está pronto para aceitar conexões TCP.
- ( B ) Garante apenas que o container do serviço `banco` foi criado e iniciado antes do container `backend`.
- ( C ) Faz com que o `backend` compartilhe a mesma memória e o mesmo PID do `banco`.
- ( D ) Bloqueia o tráfego de rede do `backend` para qualquer outro container além do `banco`.

---

### Questão 09 (1,0 ponto)
Qual é a finalidade de utilizar um arquivo `.env` localizado na mesma pasta do arquivo `docker-compose.yml`?
- ( A ) Compilar o código-fonte C++ antes de criar os containers.
- ( B ) Fornecer variáveis de ambiente para interpolação no `docker-compose.yml`, permitindo separar senhas e configurações sensíveis do controle de versão (Git).
- ( C ) Substituir o comando `docker build` por um script em lote.
- ( D ) Criar backups automáticos dos volumes nomeados a cada 24 horas.

---

### Questão 10 (1,0 ponto)
Se um container precisa de isolamento total de rede, de modo que ele não possua nenhuma interface de rede externa além do loopback (`lo`) e seja incapaz de se comunicar com o host ou com outros containers, qual driver de rede deve ser atribuído a ele?
- ( A ) `bridge`
- ( B ) `host`
- ( C ) `none`
- ( D ) `overlay`
