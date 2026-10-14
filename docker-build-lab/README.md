# Dockerfile — Construindo Imagens Próprias (10 VMs para equipes)

Aula prática de Dockerfile para turmas de curso técnico em informática, dando
sequência ao `docker-intro-lab`. A turma é dividida em 10 equipes; cada
equipe conecta via SSH numa VM própria (um container isolado), onde ela
mesma:

1. instala o Docker (`sudo apt install docker.io`) e inicia com
   `iniciar-docker` — mesmo procedimento do `docker-intro-lab`;
2. escreve o próprio `index.html` com `nano`;
3. escreve o próprio `Dockerfile` (`FROM` + `COPY` + `EXPOSE`);
4. constrói a imagem (`docker build -t meu-site:v1 .`) e roda um
   container a partir dela;
5. edita o `index.html` e publica uma segunda versão (`v2`) — para
   sentir na prática que, diferente do laboratório anterior (volume
   montado), agora é preciso **reconstruir a imagem** para o conteúdo
   mudar.

Slides de apoio (`Slides_Dockerfile.pptx` / `.pdf`) e o roteiro impresso da
atividade (`Atividade_Pratica.pdf`) estão nesta mesma pasta.

Este laboratório é **independente**, mas pressupõe que a turma já passou
pelo `docker-intro-lab` (sabe instalar e iniciar o Docker, usar `-d -p -v
--name`). Reaproveita a mesma técnica de Docker-in-Docker e a mesma
convenção de porta SSH (**22NN**, uma por equipe — nunca dois
laboratórios rodam ao mesmo tempo na mesma máquina). A porta HTTP deste
laboratório é uma faixa própria, **8401–8410**, diferente da faixa do
`docker-intro-lab` (8301–8310), para não colidir caso as duas pastas
sejam clonadas na mesma máquina.

---

## Como isso funciona por baixo dos panos (Docker-in-Docker)

Idêntico ao `docker-intro-lab`: cada VM de equipe já É um container
Docker rodando na sua máquina, em modo `privileged`, o que dá a ela
acesso ao kernel necessário para rodar outro daemon Docker "dentro".
`storage-driver: vfs` e `iptables: false` já vêm pré-configurados na
imagem (o aluno não precisa saber disso) para essa técnica funcionar de
forma confiável em qualquer host. Veja o `README.md` do `docker-intro-lab`
para os detalhes completos — aqui a única mudança é o que a equipe faz
*depois* de o Docker estar pronto: em vez de só rodar uma imagem pronta,
ela constrói a própria.

---

## Como subir o laboratório

Requisitos: Docker e Docker Compose na máquina que vai rodar os
containers, portas 2201–2210 e 8401–8410 livres nela, e os
computadores/celulares das equipes na mesma rede local dessa máquina.

```bash
cd docker-build-lab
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
| 01 | team01 | 2201 | team01pass | 8401 |
| 02 | team02 | 2202 | team02pass | 8402 |
| 03 | team03 | 2203 | team03pass | 8403 |
| 04 | team04 | 2204 | team04pass | 8404 |
| 05 | team05 | 2205 | team05pass | 8405 |
| 06 | team06 | 2206 | team06pass | 8406 |
| 07 | team07 | 2207 | team07pass | 8407 |
| 08 | team08 | 2208 | team08pass | 8408 |
| 09 | team09 | 2209 | team09pass | 8409 |
| 10 | team10 | 2210 | team10pass | 8410 |

As senhas padrão vêm de `docker-compose.yml` (variável `TEAM_PASSWORD`
de cada serviço) — troque lá se quiser senhas diferentes, antes de
subir os containers.

Dentro da VM, cada equipe trabalha em `~/meu-app` (pasta vazia, criada
automaticamente) e deve publicar o próprio container na porta **8080**
*interna* (`sudo docker run -d -p 8080:80 ...`) — é essa porta que o
`docker-compose.yml` já mapeia para a porta pública 84NN de cada
equipe.

---

## ⚠️ TESTE ISSO ANTES DA AULA

Como no `docker-intro-lab`, Docker-in-Docker depende de detalhes do
kernel/host que não são testados por você nesta conversa. Faça este
teste com **pelo menos 1-2 dias de antecedência**, não na véspera:

```bash
cd docker-build-lab
docker compose up -d --build team01
docker compose logs -f team01        # espera "Usuário team01 configurado com sucesso!"

ssh team01@localhost -p 2201         # senha: team01pass
# dentro da VM da equipe 01:
sudo apt update && sudo apt install -y docker.io
iniciar-docker                       # espera o daemon ficar pronto de verdade
cd ~/meu-app
nano index.html                      # escreva qualquer HTML e salve
nano Dockerfile                      # FROM nginx:alpine / COPY index.html .../html/ / EXPOSE 80
sudo docker build -t meu-site:v1 .
sudo docker run -d --name meusite -p 8080:80 meu-site:v1
curl localhost:8080                  # tem que devolver o HTML escrito
exit
```

E de fora (no navegador ou com `curl`, na própria máquina host):

```bash
curl localhost:8401                  # tem que devolver o mesmo HTML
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
docker-build-lab/
├── Slides_Dockerfile.pptx / .pdf   # slides da aula
├── Atividade_Pratica.pdf            # roteiro impresso entregue às equipes
├── docker-compose.yml               # define as 10 VMs (portas, privileged, volumes)
├── Dockerfile                       # imagem base da VM (Ubuntu + SSH + sudo, sem Docker)
├── workspace/teamNN/                 # Dockerfile + index.html de cada equipe (volume, sobrevive a restart)
├── scripts/
│   ├── setup-users.sh                 # entrypoint: cria o usuário e a pasta ~/meu-app vazia
│   ├── healthcheck.sh
│   ├── iniciar-docker.sh               # copiado p/ dentro da VM como "iniciar-docker"
│   ├── destruir_ambiente.sh            # roda no host: derruba containers/volumes/imagem depois da aula
│   └── revisar_imagens.sh             # mostra o Dockerfile + index.html de todas as equipes (roda no host)
└── README.md
```

---

## Como revisar depois da aula

```bash
./scripts/revisar_imagens.sh
```

Mostra o `Dockerfile` e o `index.html` finais de cada equipe direto do
host — não precisa dos containers ativos nem de SSH, porque
`workspace/teamNN` é volume montado.

---

## Troubleshooting

Os problemas de Docker-in-Docker (daemon que não sobe, erro de cgroup,
`permission denied` no socket, porta ocupada, sem internet dentro da
VM...) são exatamente os mesmos do `docker-intro-lab` — veja a seção
Troubleshooting do README daquele laboratório para o diagnóstico
completo. Problemas específicos deste laboratório:

**`docker build` diz "Dockerfile: no such file or directory".** A
equipe rodou o comando fora de `~/meu-app`, ou o arquivo se chama
diferente de `Dockerfile` (sem extensão, D maiúsculo). Confira com
`ls -la ~/meu-app`.

**A equipe editou o `index.html` mas o site continua mostrando a
versão antiga.** É o comportamento esperado até reconstruir a imagem —
diferente do `docker-intro-lab` (volume), aqui o conteúdo fica
"congelado" dentro da imagem no momento do `docker build`. É exatamente
o que a atividade pede para eles perceberem no passo da versão `v2`:
reconstruir (`docker build -t meu-site:v2 .`) e recriar o container a
partir da nova imagem.

**`docker build` demora muito ou falha baixando `nginx:alpine`.** A VM
da equipe não tem internet — confira a rede da máquina host e se o
firewall não está bloqueando a saída dos containers (mesmo sintoma do
`hello-world` no `docker-intro-lab`).

**Quero reiniciar tudo do zero (outra turma, outro dia).**

```bash
docker compose down -v      # o -v também apaga os volumes de dados do Docker aninhado
rm -rf workspace/*
docker compose up -d --build
```

**Quero resetar só uma equipe.**

```bash
docker compose stop team03
docker compose rm -f team03
docker volume rm docker-build-lab_team03_docker_data
rm -rf workspace/team03
docker compose up -d --build team03
```
