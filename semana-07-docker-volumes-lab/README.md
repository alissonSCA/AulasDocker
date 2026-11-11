# Volumes: Provando a Persistência (10 VMs para equipes)

Aula prática sobre volumes do Docker para turmas de curso técnico em
informática, dando sequência ao `docker-intro-lab` e antecedendo o
`docker-build-lab`. A turma já usou `-v` no `docker-intro-lab`, mas sem
que isso fosse explicado — esta aula fecha essa lacuna: o que é a
camada gravável de um container, o que é um bind mount e o que é um
named volume, e o que sobrevive (ou não) em cada situação.

A turma é dividida em 10 equipes; cada equipe conecta via SSH numa VM
própria (um container isolado), onde ela mesma roda o **mesmo tipo de
site três vezes** — sem volume, com bind mount, com named volume — e
compara na prática o que acontece com o conteúdo em cada caso:

1. **Sem volume**: sobe um container, edita o conteúdo por dentro
   (`docker exec`), remove o container e sobe outro do zero — o
   conteúdo desaparece, porque vivia só na camada gravável do
   container antigo.
2. **Bind mount**: cria uma pasta na própria VM (`~/meu-site-bind`),
   monta com `-v ~/meu-site-bind:/usr/share/nginx/html`, edita **pelo
   host** e vê a mudança refletir na hora — sem tocar no container.
   Confirma com `docker inspect` que o `Source` é exatamente a pasta
   que a equipe escolheu.
3. **Named volume**: cria um volume com `docker volume create`, monta
   por nome (`-v dados-do-site:/usr/share/nginx/html`), percebe que o
   Docker populou o volume vazio automaticamente com o conteúdo da
   imagem, edita por dentro do container, remove o container e sobe um
   **container novo diferente** apontando para o mesmo volume — o
   conteúdo sobrevive, porque agora mora no volume, não no container.

Slides de apoio (`Slides_Volumes.pptx` / `.pdf`) e o roteiro impresso
da atividade (`Atividade_Pratica.pdf`) estão nesta mesma pasta.

Este laboratório é **independente**, mas pressupõe que a turma já
passou pelo `docker-intro-lab` (sabe instalar e iniciar o Docker, usar
`-d -p -v --name`, conectar por SSH). Reaproveita a mesma técnica de
Docker-in-Docker e a mesma convenção de porta SSH (**22NN**, uma por
equipe — nunca dois laboratórios rodam ao mesmo tempo na mesma
máquina). A porta HTTP deste laboratório é uma faixa própria,
**8501–8510**, diferente das faixas do `docker-intro-lab` (8301–8310) e
do `docker-build-lab` (8401–8410), para não colidir caso as três
pastas sejam clonadas na mesma máquina.

---

## Como isso funciona por baixo dos panos (Docker-in-Docker)

Idêntico ao `docker-intro-lab` e ao `docker-build-lab`: cada VM de
equipe já É um container Docker rodando na sua máquina, em modo
`privileged`, o que dá a ela acesso ao kernel necessário para rodar
outro daemon Docker "dentro". `storage-driver: vfs` e `iptables:
false` já vêm pré-configurados na imagem (o aluno não precisa saber
disso) para essa técnica funcionar de forma confiável em qualquer
host. Veja o `README.md` do `docker-intro-lab` para os detalhes
completos — aqui a única mudança é o que a equipe faz *depois* de o
Docker estar pronto: em vez de só rodar uma imagem pronta uma vez, ela
repete o mesmo `docker run` três vezes, variando só a forma de
persistência, para comparar o resultado.

---

## Como subir o laboratório

Requisitos: Docker e Docker Compose na máquina que vai rodar os
containers, portas 2201–2210 e 8501–8510 livres nela, e os
computadores/celulares das equipes na mesma rede local dessa máquina.

```bash
cd docker-volumes-lab
docker compose up -d --build
```

No dia da aula, descubra o IP da máquina na rede local (`ip a` ou
`hostname -I` no Linux, `ipconfig` no Windows) e anote na lousa — esse
endereço muda de rede para rede, então avise a turma verbalmente ou
escreva no quadro (a Atividade impressa tem um espaço reservado para
isso).

Cada equipe conecta com:

```bash
ssh teamNN@IP_DA_MAQUINA -p 22NN
```

| Equipe | Usuário | Porta SSH | Senha padrão | Porta HTTP (pra ver o site no navegador) |
|---|---|---|---|---|
| 01 | team01 | 2201 | team01pass | 8501 |
| 02 | team02 | 2202 | team02pass | 8502 |
| 03 | team03 | 2203 | team03pass | 8503 |
| 04 | team04 | 2204 | team04pass | 8504 |
| 05 | team05 | 2205 | team05pass | 8505 |
| 06 | team06 | 2206 | team06pass | 8506 |
| 07 | team07 | 2207 | team07pass | 8507 |
| 08 | team08 | 2208 | team08pass | 8508 |
| 09 | team09 | 2209 | team09pass | 8509 |
| 10 | team10 | 2210 | team10pass | 8510 |

As senhas padrão vêm de `docker-compose.yml` (variável `TEAM_PASSWORD`
de cada serviço) — troque lá se quiser senhas diferentes, antes de
subir os containers.

Dentro da VM, cada equipe publica sempre na porta **8080** *interna*
(`sudo docker run -d -p 8080:80 ...`) — é essa porta que o
`docker-compose.yml` já mapeia para a porta pública 85NN de cada
equipe. Ao final, cada equipe salva um `respostas.txt` em
`~/entrega` (pasta vazia, criada automaticamente, montada como volume
— sobrevive a qualquer restart da VM).

---

## ⚠️ TESTE ISSO ANTES DA AULA

Como nos outros laboratórios, Docker-in-Docker depende de detalhes do
kernel/host que não são testados por você nesta conversa. Faça este
teste com **pelo menos 1-2 dias de antecedência**, não na véspera:

```bash
cd docker-volumes-lab
docker compose up -d --build team01
docker compose logs -f team01        # espera "Usuário team01 configurado com sucesso!"

ssh team01@localhost -p 2201         # senha: team01pass
# dentro da VM da equipe 01:
sudo apt update && sudo apt install -y docker.io
iniciar-docker                       # espera o daemon ficar pronto de verdade

# Parte 1 — sem volume
sudo docker run -d --name site-teste -p 8080:80 nginx
curl localhost:8080
sudo docker exec site-teste sh -c "echo 'teste' > /usr/share/nginx/html/index.html"
curl localhost:8080                  # tem que mostrar "teste"
sudo docker rm -f site-teste
sudo docker run -d --name site-teste -p 8080:80 nginx
curl localhost:8080                  # tem que voltar à página padrão do nginx

# Parte 2 — bind mount
mkdir -p ~/meu-site-bind
echo "bind ok" > ~/meu-site-bind/index.html
sudo docker rm -f site-teste
sudo docker run -d --name site-teste -p 8080:80 -v ~/meu-site-bind:/usr/share/nginx/html nginx
curl localhost:8080                  # tem que mostrar "bind ok"

# Parte 3 — named volume
sudo docker volume create dados-do-site
sudo docker rm -f site-teste
sudo docker run -d --name site-teste -p 8080:80 -v dados-do-site:/usr/share/nginx/html nginx
curl localhost:8080                  # página padrão do nginx (volume foi populado sozinho)
exit
```

E de fora (no navegador ou com `curl`, na própria máquina host):

```bash
curl localhost:8501                  # tem que devolver o mesmo HTML do último teste acima
```

Se tudo isso funcionou, pode confiar no laboratório para a turma
inteira. Se algo falhou, veja a seção de Troubleshooting abaixo (e a do
`docker-intro-lab`, que cobre os mesmos problemas de Docker-in-Docker)
antes de repetir para as outras 9 equipes.

Depois do teste, se quiser resetar a equipe 01 para o dia da aula:

```bash
docker compose down
rm -rf workspace/team01
docker compose up -d --build
```

---

## Estrutura do projeto

```
docker-volumes-lab/
├── Slides_Volumes.pptx / .pdf       # slides da aula
├── Atividade_Pratica.pdf            # roteiro impresso entregue às equipes
├── docker-compose.yml               # define as 10 VMs (portas, privileged, volumes)
├── Dockerfile                       # imagem base da VM (Ubuntu + SSH + sudo, sem Docker)
├── workspace/teamNN/                 # entrega (respostas.txt) de cada equipe (volume, sobrevive a restart)
├── scripts/
│   ├── setup-users.sh                 # entrypoint: cria o usuário e a pasta ~/entrega vazia
│   ├── healthcheck.sh
│   ├── iniciar-docker.sh               # copiado p/ dentro da VM como "iniciar-docker"
│   ├── destruir_ambiente.sh            # roda no host: derruba containers/volumes/imagem depois da aula
│   └── revisar_respostas.sh           # mostra o respostas.txt de todas as equipes (roda no host)
└── README.md
```

---

## Como revisar depois da aula

```bash
./scripts/revisar_respostas.sh
```

Mostra o `respostas.txt` final de cada equipe direto do host — não
precisa dos containers ativos nem de SSH, porque `workspace/teamNN` é
volume montado.

---

## Troubleshooting

Os problemas de Docker-in-Docker (daemon que não sobe, erro de cgroup,
`permission denied` no socket, porta ocupada, sem internet dentro da
VM...) são exatamente os mesmos do `docker-intro-lab` — veja a seção
Troubleshooting do README daquele laboratório para o diagnóstico
completo. Problemas específicos deste laboratório:

**Na Parte 1, o conteúdo continua lá mesmo depois do `docker rm` +
novo `docker run`.** Confira se o `docker rm -f site-teste` de fato
rodou antes do novo `docker run` — se o container antigo continuar
vivo (nome duplicado), o `docker run` novo teria falhado com erro
"nome já em uso", não silenciosamente reaproveitado o container
antigo. Peça para a equipe rodar `docker ps -a` e conferir se só
existe um `site-teste`.

**Na Parte 2, a equipe editou pelo host mas o `curl` não mudou.** O
bind mount provavelmente não foi montado no caminho certo — confira
com `docker inspect site-teste --format '{{json .Mounts}}'` se o
`Source` bate com `~/meu-site-bind` (caminho absoluto) e o
`Destination` é `/usr/share/nginx/html`.

**Na Parte 3, o `docker volume create` diz que o volume já existe.**
Normal se a equipe está repetindo a atividade (ex.: no Desafio extra)
— `docker volume create` com um nome existente não dá erro, só reusa o
volume, então o conteúdo antigo continua lá. Se isso confundir a
demonstração, apague o volume antes: `docker volume rm dados-do-site`
(só funciona se nenhum container estiver usando ele).

**Quero reiniciar tudo do zero (outra turma, outro dia).**

```bash
docker compose down -v      # o -v também apaga os volumes de dados do Docker aninhado
                             # (inclui os named volumes que cada equipe criou por dentro da VM)
rm -rf workspace/*
docker compose up -d --build
```

**Quero resetar só uma equipe.**

```bash
docker compose stop team03
docker compose rm -f team03
docker volume rm docker-volumes-lab_team03_docker_data
rm -rf workspace/team03
docker compose up -d --build team03
```
