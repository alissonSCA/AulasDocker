# Gabarito — Atividade de Revisão "Encontre e corrija o erro"

## Item 1 — Falta `apt-get update`
- **Resultado esperado ao rodar:** o build falha com `E: Unable to locate package curl`. A imagem `ubuntu` vem sem a lista de pacotes.
- **Correção:**
  ```dockerfile
  FROM ubuntu:22.04
  RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*
  ```
- **Confirmação:** o build termina com sucesso e `docker run --rm item1 curl --version` mostra a versão do curl.

## Item 2 — Nginx vai para segundo plano
- **Resultado esperado ao rodar:** `docker ps -a` mostra o container `Exited (0)` poucos segundos depois de iniciar. O `nginx` se coloca em segundo plano (daemon), o processo principal termina e o container para junto.
- **Correção:** `CMD ["nginx", "-g", "daemon off;"]`
- **Confirmação:** depois de reconstruir e recriar, `docker ps` mostra o container `Up` e `curl http://localhost:8080` devolve a página padrão do Nginx.

## Item 3 — Portas invertidas no `-p`
- **Resultado esperado ao rodar:** o `curl` falha (`Connection refused`). O formato é `-p PORTA_DO_COMPUTADOR:PORTA_DO_CONTAINER`; o Nginx escuta na 80 dentro do container.
- **Correção:** `docker run -d --name item3 -p 8080:80 nginx:alpine`
- **Confirmação:** `curl http://localhost:8080` mostra `Welcome to nginx!`.

## Item 4 — Rede padrão não resolve nomes
- **Resultado esperado ao rodar:** `wget: bad address 'servidor'`.
- **Correção:** criar uma rede e colocar os dois containers nela.
  ```bash
  docker rm -f servidor
  docker network create rede-item4
  docker run -d --name servidor --network rede-item4 nginx:alpine
  docker run --rm --network rede-item4 alpine wget -qO- http://servidor
  ```
- **Confirmação:** aparece o HTML do Nginx.

## Item 5 — Volume nomeado não declarado na raiz
- **Resultado esperado ao rodar:** erro parecido com `service "banco" refers to undefined volume dados: invalid compose project`.
- **Correção:** acrescentar no final do arquivo:
  ```yaml
  volumes:
    dados:
  ```
- **Confirmação:** `docker compose up -d` sobe o banco e `docker volume ls` mostra `item5_dados`.

## Item 6 — `localhost` é o próprio container
- **Resultado esperado ao rodar:** o primeiro `ping` falha (`bad address 'localhost-banco'`) e o segundo, em `localhost`, funciona. Só que `localhost` dentro do `app` é **o próprio `app`**, não o banco.
- **Correção:** `DB_HOST: banco` (o nome do serviço).
- **Confirmação:** rodando de novo, o log do `app` mostra `PING banco (172.x.x.x)` com respostas, e o IP é o do container do banco (`docker compose exec banco hostname -i`).

## Item 7 — `image` fora do serviço
- **Resultado esperado ao rodar:** erro de leitura do YAML apontando a linha 4, com o texto `mapping values are not allowed in this context`.
- **Correção:** `image` e `ports` precisam estar 2 espaços **dentro** de `web`:
  ```yaml
  services:
    web:
      image: nginx:alpine
      ports:
        - "8080:80"
  ```
- **Confirmação:** `docker compose up -d` sobe o serviço e `curl http://localhost:8080` responde.

## Item 8 — O `-v` apaga os volumes
- **Explicação:** `docker compose down -v` remove os containers **e os volumes nomeados** da stack, então o banco recomeça vazio.
- **Comando certo:** `docker compose down` seguido de `docker compose up -d` (ou simplesmente `docker compose restart`).
