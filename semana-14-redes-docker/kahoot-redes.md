# Quiz Kahoot: Redes no Docker — Gabarito e Perguntas

**Público:** Alunos do Curso Técnico em Informática  
**Quantidade:** 20 questões  
**Uso do professor:** Projete na tela e realize debate breve após cada rodada.

---

| # | Pergunta | Opção 1 | Opção 2 | Opção 3 | Opção 4 | Correta | Tempo |
|---|---|---|---|---|---|:---:|:---:|
| 1 | Qual é o driver de rede padrão criado pelo Docker quando um container é iniciado sem a flag `--network`? | host | bridge | none | overlay | **2** | 20s |
| 2 | O que acontece quando você tenta fazer ping entre dois containers pelo NOME na rede bridge PADRÃO? | Funciona normalmente | O container reinicia | Falha, pois não há DNS embutido habilitado | O Docker trava | **3** | 30s |
| 3 | Qual o comando correto para criar uma rede bridge chamada `minha-rede`? | `docker network make minha-rede` | `docker network create minha-rede` | `docker create network --bridge` | `docker run --network create minha-rede` | **2** | 20s |
| 4 | Em uma rede bridge CUSTOMIZADA (criada pelo usuário), como um container encontra outro container? | Apenas por endereço MAC | Apenas se estiverem na porta 80 | Pelo nome do container via DNS interno do Docker | Apenas configurando manualmente o `/etc/hosts` do host | **3** | 30s |
| 5 | Qual comando permite listar todas as redes Docker disponíveis no host? | `docker net list` | `docker list networks` | `docker network ls` | `docker show networks` | **2** | 20s |
| 6 | Qual o comando usado para ver detalhes técnicos de uma rede, como sub-rede, gateway e containers conectados? | `docker network inspect <rede>` | `docker network view <rede>` | `docker network cat <rede>` | `docker inspect-net <rede>` | **1** | 20s |
| 7 | O driver de rede `none` faz o quê em um container? | Desativa qualquer acesso a disco | Remove a pilha de rede, deixando o container totalmente isolado | Conecta direto à internet sem firewall | Abre todas as portas do host | **2** | 20s |
| 8 | No driver de rede `host`, o que acontece com a porta do container? | Ela é encapsulada em VPN | Ela é mapeada em uma rede virtual | O container usa a própria interface de rede do host diretamente | Não é possível rodar serviços web | **3** | 30s |
| 9 | Se o container A está na rede `rede-alpha` e o container B está na rede `rede-beta`, eles conseguem se comunicar diretamente por padrão? | Sim, pois o Docker une todas as redes | Não, redes Docker oferecem isolamento completo de tráfego | Sim, se tiverem o mesmo nome | Apenas se o host reiniciar | **2** | 20s |
| 10 | Qual comando conecta um container já em execução chamado `banco` a uma rede chamada `rede-app`? | `docker network join rede-app banco` | `docker network attach rede-app banco` | `docker network connect rede-app banco` | `docker container link banco rede-app` | **3** | 20s |
| 11 | Qual comando desconecta um container chamado `web` de uma rede chamada `rede-legada`? | `docker network disconnect rede-legada web` | `docker network remove web rede-legada` | `docker network leave rede-legada web` | `docker network drop web` | **1** | 20s |
| 12 | O que a flag `--network host` faz com o isolamento de rede do container? | Aumenta o isolamento com firewall extra | Elimina o isolamento de rede entre o container e o sistema hospedeiro | Cria um túnel SSH automático | Criptografa o tráfego do container | **2** | 30s |
| 13 | Em `docker run -p 8080:80 nginx`, se dois containers estiverem na MESMA rede bridge customizada, qual porta eles usam para se comunicar entre si? | Obrigatoriamente 8080 | A porta 80 interna diretamente | Uma porta aleatória gerada pelo kernel | Eles precisam passar pela internet | **2** | 30s |
| 14 | É necessário publicar portas com `-p` para que containers na MESMA rede customizada conversem entre si? | Sim, sempre | Não, a comunicação interna ocorre livremente em qualquer porta do serviço | Sim, mas só se for HTTP | Apenas se o firewall estiver ativo | **2** | 30s |
| 15 | Qual comando apaga uma rede chamada `rede-teste`? | `docker network delete rede-teste` | `docker network rm rede-teste` | `docker network kill rede-teste` | `docker network drop rede-teste` | **2** | 20s |
| 16 | O que acontece se tentarmos apagar uma rede que possui containers ativos conectados a ela? | O Docker apaga os containers | O Docker exibe um erro impedindo a remoção | A rede vira pública automaticamente | O host é reiniciado | **2** | 20s |
| 17 | Qual comando remove de uma só vez todas as redes que não estão sendo utilizadas por nenhum container? | `docker network clean` | `docker network purge` | `docker network prune` | `docker network rm --all` | **3** | 20s |
| 18 | Qual componente atua na resolução de nomes de containers em redes personalizadas? | Servidor BIND externo | Servidor DNS embutido no daemon do Docker (`127.0.0.11`) | Um arquivo estático gravado no pendrive | A tabela ARP do roteador físico | **2** | 30s |
| 19 | Qual é o alias de rede (`--network-alias`) em um container? | Uma senha para entrar na rede | Um nome alternativo pelo qual o container pode ser resolvido no DNS da rede | Um limite de velocidade de banda | O nome do usuário Linux do container | **2** | 30s |
| 20 | Por que NÃO devemos usar `--network host` para todos os containers indiscriminadamente? | Porque gasta mais memória RAM | Porque quebra o isolamento de segurança e pode gerar conflito de portas no host | Porque o comando `docker ps` para de funcionar | Porque não suporta Linux | **2** | 30s |

---

## Comentários e Justificativas para o Professor

1. **Questão 1:** O driver `bridge` é o padrão de fábrica da instalação do Docker para containers independentes.
2. **Questão 2:** A bridge padrão (`bridge`) mantém compatibilidade retroativa e não ativa o DNS embutido (exigia o antigo `--link`). Redes criadas pelo usuário sim ativam o DNS.
3. **Questão 3:** A sintaxe oficial do CLI é `docker network create <nome>`.
4. **Questão 4:** O serviço de DNS embutido do Docker intercepta as requisições na porta 53 (`127.0.0.11`) e responde com o IP correspondente ao nome do container na rede.
5. **Questão 5:** `docker network ls` lista redes, `docker volume ls` lista volumes, `docker image ls` lista imagens.
6. **Questão 6:** `docker network inspect` retorna o JSON completo com detalhes de IPAM, subnets e containers conectados.
7. **Questão 7:** O modo `none` desabilita pilhas de rede, atribuindo apenas a interface `lo` (loopback).
8. **Questão 8:** Com `--network host`, o container compartilha diretamente a tabela de sockets do sistema operacional host.
9. **Questão 9:** Redes no Docker funcionam como VLANs virtuais isoladas no kernel através de bridges Linux e regras de `iptables`.
10. **Questão 10:** O comando `docker network connect` conecta dinamicamente um container ativo a uma nova rede sem precisar reiniciá-lo.
11. **Questão 11:** O comando `docker network disconnect` remove uma das interfaces virtuais conectadas ao container.
12. **Questão 12:** Reduz drasticamente o isolamento, pois processos no container têm visibilidade das interfaces e portas locais da máquina hospedeira.
13. **Questão 13:** A comunicação interna entre containers na mesma rede atinge diretamente as portas expostas da aplicação (ex: porta 80), independente do `-p` configurado para o host.
14. **Questão 14:** A flag `-p` serve apenas para expor portas para FORA do host (para o navegador ou rede externa). Na rede interna, todas as portas são alcançáveis entre si.
15. **Questão 15:** O comando para exclusão é `docker network rm`.
16. **Questão 16:** O Docker bloqueia a exclusão de redes ocupadas para evitar corrupção de tabelas de roteamento de containers ativos.
17. **Questão 17:** O comando de limpeza padrão de recursos órfãos no Docker é sempre `prune`.
18. **Questão 18:** O endereço IP virtual `127.0.0.11` é o resolver padrão inserido no `/etc/resolv.conf` de containers em redes personalizadas.
19. **Questão 19:** O alias permite que múltiplos containers compartilhem um mesmo nome de domínio na rede interna (balanceamento simples round-robin) ou usem apelidos.
20. **Questão 20:** No modo host, se dois containers tentarem escutar na porta 80, haverá colisão (`bind: address already in use`), anulando a vantagem de isolamento dos containers.
