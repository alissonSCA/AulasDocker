# Atividade — Redes no Docker: comunicação por nome e isolamento

**Objetivo:** mostrar, com testes, que (1) a rede `bridge` padrão não resolve nomes de containers, (2) uma rede criada pela equipe resolve, (3) redes diferentes são isoladas e (4) containers conversam por HTTP sem publicar portas.

**Ambiente:** um computador Linux com Docker por equipe.
**Imagens usadas:** `alpine`, `nginx:alpine`

> Se aparecer `permission denied while trying to connect to the Docker daemon socket`, coloque `sudo` antes de cada comando `docker`.

---

## Parte 1 — Conhecer as redes que já existem

```bash
docker network ls
```

**✅ Resultado esperado:** três redes padrão: `bridge`, `host` e `none`.

---

## Parte 2 — A rede `bridge` padrão não resolve nomes

```bash
docker run -d --name c1 alpine sleep 3600
docker run -d --name c2 alpine sleep 3600
docker exec c1 ping -c 2 c2
```

**✅ Resultado esperado:** `ping: bad address 'c2'`

Agora pelo IP:

```bash
docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' c2
docker exec c1 ping -c 2 <IP_QUE_APARECEU>
```

**✅ Resultado esperado:** o primeiro comando mostra um IP como `172.17.0.3`; o ping por IP funciona (`2 packets received, 0% packet loss`).

**Conclusão:** na rede padrão, os containers se alcançam só por IP, e o IP muda cada vez que o container é recriado.

```bash
docker rm -f c1 c2
```

---

## Parte 3 — Rede própria: comunicação por nome

```bash
docker network create rede-lab
docker network inspect rede-lab
```

**✅ Resultado esperado:** o `inspect` mostra `"Driver": "bridge"` e uma sub-rede própria (ex.: `172.18.0.0/16`), diferente da `172.17.0.0/16` da rede padrão.

```bash
docker run -d --name api     --network rede-lab nginx:alpine
docker run -d --name cliente --network rede-lab alpine sleep 3600
docker exec cliente ping -c 2 api
```

**✅ Resultado esperado:** `PING api (172.18.0.2)` … `2 packets received, 0% packet loss`. O Docker resolveu o nome `api`.

---

## Parte 4 — Comunicação HTTP sem publicar portas

O container `api` é um Nginx, mas foi criado **sem** `-p`.

```bash
docker exec cliente wget -qO- http://api | grep title
curl http://localhost
```

**✅ Resultado esperado:**
- O primeiro comando mostra `<title>Welcome to nginx!</title>`: o `cliente` acessou o site pelo nome.
- O `curl` no computador falha (`Connection refused` ou `Failed to connect`): a porta não foi publicada para fora.

**Conclusão:** containers na mesma rede conversam entre si sem `-p`. O `-p` só serve para quem está **fora** do Docker.

---

## Parte 5 — Isolamento entre redes

```bash
docker network create rede-isolada
docker run -d --name isolado --network rede-isolada alpine sleep 3600
docker exec cliente ping -c 2 -W 2 isolado
```

**✅ Resultado esperado:** `ping: bad address 'isolado'`. Containers em redes diferentes não se enxergam.

Conecte o `isolado` também à `rede-lab`:

```bash
docker network connect rede-lab isolado
docker exec cliente ping -c 2 isolado
docker inspect -f '{{range $nome, $_ := .NetworkSettings.Networks}}{{$nome}} {{end}}' isolado
```

**✅ Resultado esperado:** o ping funciona e o último comando lista as duas redes: `rede-isolada rede-lab`. Um container pode estar em várias redes ao mesmo tempo.

---

## Parte 6 — Desafio (sem roteiro)

Monte sozinhos o cenário abaixo e mostre ao professor:

1. Uma rede chamada `rede-desafio`.
2. Um container `banco` (imagem `alpine`, comando `sleep 3600`) **somente** na `rede-desafio`.
3. Um container `app` (imagem `alpine`, comando `sleep 3600`) **somente** na `rede-desafio`.
4. Um container `intruso` (imagem `alpine`, comando `sleep 3600`) na rede padrão.

**✅ Resultado esperado:**

| Teste | Resultado |
|---|---|
| `docker exec app ping -c 1 banco` | funciona (`1 packets received`) |
| `docker exec intruso ping -c 1 banco` | `ping: bad address 'banco'` |
| `docker network inspect rede-desafio` | lista `banco` e `app`, mas não `intruso` |

---

## Entrega — responda em uma frase cada

1. Por que o `ping c2` falhou na Parte 2 e o `ping api` funcionou na Parte 3?
2. O `cliente` acessou o Nginx sem `-p`. Para que serve o `-p`, então?
3. Qual comando coloca um container que já está rodando em outra rede?

---

## Limpeza

```bash
docker rm -f api cliente isolado banco app intruso
docker network rm rede-lab rede-isolada rede-desafio
```
