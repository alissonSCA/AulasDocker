# Avaliação Periódica 2 (AP2) — Docker e Orquestração
**Curso:** Técnico em Informática  
**Disciplina:** Docker e Administração de Sistemas  
**Professor:** Alisson Sampaio de Carvalho Alencar  
**Versão da Prova:** **VERSÃO B**  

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
Qual é a diferença fundamental no comportamento de resolução de nomes (DNS) entre a rede bridge PADRÃO do Docker e uma rede bridge CUSTOMIZADA (criada com `docker network create`)?
- ( A ) A bridge padrão possui DNS automático ativado por padrão; a customizada requer configuração manual de `/etc/hosts`.
- ( B ) Na bridge customizada, containers na mesma rede conseguem se comunicar diretamente através do nome do container via DNS interno do Docker; na bridge padrão, isso não ocorre.
- ( C ) Ambas as bridges oferecem exatamente o mesmo comportamento de resolução por nome.
- ( D ) A bridge customizada não permite atribuir apelidos ou hostnames aos containers.

---

### Questão 02 (1,0 ponto)
Analise o comando executado no terminal:
`docker run -d --name mysql-db -v db_volume:/var/lib/mysql -p 3306:3306 mysql:8.0`
A respeito da instrução `-v db_volume:/var/lib/mysql`, é correto afirmar:
- ( A ) Trata-se de um Named Volume, onde o Docker gerencia a área de armazenamento no host, preservando os dados mesmo após a destruição do container `mysql-db`.
- ( B ) O volume aponta para um arquivo de texto compactado na raiz do sistema operacional.
- ( C ) É um Bind Mount que espelha uma pasta existente no diretório atual do terminal.
- ( D ) Os dados gravados serão perdidos imediatamente se o container parar com `docker stop`.

---

### Questão 03 (1,0 ponto)
Durante a construção de imagens com Dockerfile, qual instrução é gravada permanentemente como uma nova camada de imagem em tempo de build, e qual instrução apenas especifica o processo padrão a ser iniciado quando o container for instanciado?
- ( A ) `ENTRYPOINT` no build e `ENV` na inicialização.
- ( B ) `CMD` no build e `RUN` na inicialização.
- ( C ) `RUN` no tempo de build e `CMD` na inicialização do container.
- ( D ) `COPY` na inicialização e `WORKDIR` no tempo de build.

---

### Questão 04 (1,0 ponto)
Observe a estrutura do `Dockerfile` de uma aplicação Node.js:
```dockerfile
FROM node:18-alpine
WORKDIR /usr/src/app
COPY package.json package-lock.json ./
RUN npm install
COPY . .
EXPOSE 3000
CMD ["npm", "start"]
```
Qual é a vantagem arquitetural de executar `COPY package*.json ./` seguido de `RUN npm install` antes de copiar o resto do projeto (`COPY . .`)?
- ( A ) Garante que o Node.js rode em modo cluster.
- ( B ) Otimiza o mecanismo de cache de build: alterações no código-fonte não invalidam o cache da instalação de pacotes caso o `package.json` não tenha mudado.
- ( C ) É uma exigência sintática do Docker, pois o `COPY . .` não aceita arquivos JSON.
- ( D ) Diminui o consumo de memória RAM do container durante a sua execução.

---

### Questão 05 (1,0 ponto)
Dois containers (`backend-api` e `postgres-db`) estão associados à mesma rede customizada `rede-sistema`. Para que o `backend-api` realize consultas no banco de dados na porta 5432:
- ( A ) É obrigatório mapear a porta no host com `-p 5432:5432` no container do banco.
- ( B ) O container `backend-api` pode conectar-se diretamente ao hostname `postgres-db:5432`, sem necessidade de portas publicadas no host.
- ( C ) Os containers só conseguem se comunicar se estiverem no modo `--network host`.
- ( D ) O `backend-api` precisa solicitar permissão ao kernel através de um túnel SSH.

---

### Questão 06 (1,0 ponto)
Ao gerenciar um ecossistema de microsserviços via Docker Compose, qual comando é utilizado para derrubar toda a infraestrutura (containers, redes e portas), **mas mantendo intactos os dados armazenados em volumes nomeados**?
- ( A ) `docker compose down`
- ( B ) `docker compose down -v`
- ( C ) `docker compose purge --all`
- ( D ) `docker compose reset`

---

### Questão 07 (1,0 ponto)
Analise o trecho de um `docker-compose.yml`:
```yaml
services:
  app:
    image: python:3.10-slim
    volumes:
      - ./codigo:/app
```
O tipo de volume configurado na chave `volumes` acima classifica-se como:
- ( A ) Named Volume gerenciado em `/var/lib/docker/volumes`.
- ( B ) Bind Mount, no qual a pasta `./codigo` do host é diretamente montada em `/app` dentro do container.
- ( C ) OverlayFS efêmero.
- ( D ) Volume tmpfs em memória.

---

### Questão 08 (1,0 ponto)
Qual é a função do arquivo `.env` quando colocado na raiz do projeto onde reside o `docker-compose.yml`?
- ( A ) Gerar chaves criptográficas SSL/TLS para o Nginx.
- ( B ) Definir variáveis de ambiente que substituem parâmetros como senhas e portas no `docker-compose.yml`, evitando versionar segredos no Git.
- ( C ) Reiniciar o daemon do Docker automaticamente em caso de falha.
- ( D ) Criar uma cópia espelhada de todas as imagens no Docker Hub.

---

### Questão 09 (1,0 ponto)
Em relação à diretiva `depends_on` no Docker Compose:
- ( A ) Ela monitora a resposta HTTP do serviço dependente até que retorne status 200.
- ( B ) Ela determina apenas a ordem de criação e inicialização dos containers, não garantindo que o serviço interno (como o banco de dados) esteja 100% pronto para aceitar conexões.
- ( C ) Ela unifica os sistemas de arquivos dos containers em um único volume.
- ( D ) Ela impede que o container dependente seja reiniciado se cair.

---

### Questão 10 (1,0 ponto)
Se um processo dentro de um container Docker precisa rodar em isolamento estrito, sem qualquer tipo de conectividade de rede (sem acesso à internet, ao host ou a outros containers):
- ( A ) Deve-se utilizar o driver `--network none`.
- ( B ) Deve-se utilizar o driver `--network host`.
- ( C ) Deve-se utilizar o driver `--network bridge`.
- ( D ) Não é possível remover a conectividade de rede de um container Docker.
