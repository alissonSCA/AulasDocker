# Atividade — Dockerfile: gabarito comentado

Uso exclusivo do professor. Tempo sugerido: 50 a 60 minutos (individual ou em dupla).

## Parte 1 — Cada instrução no seu lugar

| Instrução | Letra |
|---|---|
| `FROM` | **C** |
| `RUN` | **H** |
| `COPY` | **E** |
| `ADD` | **J** |
| `WORKDIR` | **A** |
| `ENV` | **G** |
| `EXPOSE` | **I** |
| `CMD` | **B** |
| `ENTRYPOINT` | **F** |
| `# (no início da linha)` | **D** |

Sequência na ordem da folha: C, H, E, J, A, G, I, B, F, D.

## Parte 2 — Build ou execução?

1. **B** — `RUN apt-get install -y curl`. RUN roda no build e vira camada.
2. **R** — `CMD ["python", "app.py"]`. CMD roda a cada início do container.
3. **B** — `COPY index.html /usr/share/nginx/html/`. COPY copia no build; o arquivo fica congelado na imagem.
4. **B** — `Baixar a imagem base do FROM (quando ela ainda não está na máquina)`. O FROM baixa a base durante o build, se ela não estiver na máquina.
5. **R** — `Publicar a porta com -p 8080:80`. -p é opção do docker run; nada a ver com o build.
6. **R** — `ENTRYPOINT ["nginx"]`. ENTRYPOINT, como o CMD, é o que roda quando o container inicia.

## Parte 3 — Complete as lacunas

a)
```dockerfile
FROM python:3.12-slim
WORKDIR /app
ENV SAUDACAO="Olá, turma!"
COPY app.py .
CMD ["python", "app.py"]
```
b) `docker build -t saudacao:v1 .` (o ponto é o contexto: a pasta atual).

c) `docker run -d --name meuapp -p 8080:80 saudacao:v1` (aceite `-d`, `--name meuapp` e `-p` em qualquer ordem, desde que `--name` venha seguido do nome e `-p` seguido de `8080:80`).

## Parte 4 — Caça aos erros

Aceite quaisquer 5 entre os 7 abaixo:

| Onde | Problema | Correção |
|---|---|---|
| Nome do arquivo | `dockerfile.txt` não é encontrado pelo `docker build` | Renomear para `Dockerfile` (D maiúsculo, sem extensão) |
| Comando | Falta o ponto (contexto): erro “requires exactly 1 argument” | `docker build -t site:v1 .` |
| Linha 1 | `FROM ubuntu` sem tag usa `latest`, que pode mudar sem aviso | Fixar a tag, ex.: `FROM ubuntu:24.04` (ou usar `nginx:alpine`, já pronta e menor) |
| Linha 3 | `apt-get install` sem `-y` espera confirmação e o build falha | `apt-get install -y nginx` |
| Linhas 2–3 | `update` e `install` em RUNs separados: mais camadas e risco de cache desatualizado do `update` | `RUN apt-get update && apt-get install -y nginx` |
| Linha 4 | Senha no `ENV` fica gravada na imagem: qualquer um com a imagem consegue ler | Não colocar segredos no Dockerfile; passar na hora de rodar ou usar um gerenciador de segredos |
| Linhas 6–7 | `EXPOSE` não publica porta nenhuma; além disso o nginx escuta na 80, não na 8080 | `EXPOSE 80` e publicar no run com `-p 8080:80` |

Também vale aceitar o comando sem tag (`-t site` vira `site:latest`) como observação de boa prática.

## Parte 5 — Cache e ordem

a) Linhas 1 e 2 vêm do cache. A partir da linha 3 (`COPY . .`), que mudou porque o `app.py` mudou, tudo é refeito: 3, 4 e 5. Ou seja, o `pip install flask` roda de novo à toa.

b)
```dockerfile
FROM python:3.12-slim
WORKDIR /app
RUN pip install flask
COPY . .
CMD ["python", "app.py"]
```

c) Só as linhas do `COPY` e do `CMD` (4 e 5). A instalação do flask, que é a parte demorada, vem do cache. Regra: o que muda pouco em cima, o que muda muito embaixo.

## Parte 6 — Imagem ou volume?

1. **I** — O index.html e o style.css do site
2. **V** — Os arquivos do banco de dados da loja
3. **V** — As fotos que os usuários enviam (uploads)
4. **I** — A biblioteca flask, instalada com pip install
5. **V** — Os arquivos de log que a aplicação vai gerando
6. **I** — O código-fonte app.py

Regra de bolso: o que É a aplicação (código, arquivos estáticos, bibliotecas) vai na imagem; o que a aplicação PRODUZ (dados, uploads, logs) vai no volume.

## Parte 7 — Verdadeiro ou falso

1. **F** — EXPOSE só documenta. Quem publica é o -p no docker run.
2. **F** — RUN roda uma vez, no build. Quem roda a cada início é o CMD/ENTRYPOINT.
3. **V** — Apenas o último CMD do arquivo tem efeito.
4. **F** — O COPY tirou uma cópia no build; é preciso reconstruir a imagem e recriar o container.
5. **V** — D maiúsculo, sem .txt.
6. **V** — latest pode mudar sem aviso; prefira tags explícitas.
7. **F** — Ele lista o que NÃO entra no contexto do build (.git, .env, logs...).
8. **V** — Uma receita, muitos pratos: cada container ganha sua própria camada gravável.

## Parte 8 — Agora é com você

a)
```dockerfile
FROM nginx:alpine
COPY site/ /usr/share/nginx/html/
EXPOSE 80
```
Aceitar também `COPY ./site/ /usr/share/nginx/html/`. Não aceitar `COPY . /usr/share/nginx/html/` sem comentário: copiaria o próprio Dockerfile e deixaria o site em `/usr/share/nginx/html/site/`.

b) `docker build -t portal:v1 .`

c) `docker run -d --name portal -p 8080:80 portal:v1`

d)
```bash
docker build -t portal:v2 .
docker rm -f portal          # (ou docker stop portal && docker rm portal)
docker run -d --name portal -p 8080:80 portal:v2
```
Ponto-chave: sem reconstruir a imagem e recriar o container, o site continua mostrando o CSS antigo.

## Parte 9 — Explique com suas palavras

1. `RUN` roda **uma vez, durante o build**, e o resultado vira camada da imagem (ex.: `RUN apt-get install -y curl`). `CMD` define o comando que roda **toda vez que um container inicia** (ex.: `CMD ["python", "app.py"]`). Só o último CMD vale.

2. Esperado: o código da loja, as páginas e as bibliotecas fazem parte da aplicação e devem ir na imagem (são iguais em toda cópia e mudam só numa nova versão). Pedidos, cadastros e fotos de produtos enviadas são dados produzidos pela aplicação e devem ir num volume. Se os pedidos ficassem só na camada gravável, seriam perdidos no `docker rm` (por exemplo, ao trocar o container pela versão nova da imagem).
