# Avaliação Final da Disciplina (AP3) — Docker e DevOps
**Curso:** Técnico em Informática  
**Disciplina:** Docker e Administração de Sistemas  
**Professor:** Alisson Sampaio de Carvalho Alencar  
**Versão da Prova:** **VERSÃO B**  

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
Observe a topologia de segurança necessária em um sistema com microsserviços via Docker Compose:
- O serviço `web-proxy` recebe tráfego da internet e comunica-se com o serviço `backend-api`.
- O serviço `backend-api` processa a regra de negócios e comunica-se com `database`.
- O serviço `database` não deve ter contato direto com `web-proxy` nem deve ter portas expostas externamente na máquina host.

Qual é a arquitetura correta de redes declarada no `docker-compose.yml` para atender a esse isolamento?
- ( A ) Usar apenas a rede bridge padrão do sistema host.
- ( B ) Criar duas redes bridge isoladas (`rede-externa` e `rede-interna`): o `web-proxy` participa de `rede-externa`, o `database` participa de `rede-interna`, e o `backend-api` participa de **ambas**.
- ( C ) Colocar todos os três containers em `--network host`.
- ( D ) Usar uma única rede e instalar firewalls manuais com `iptables` dentro de cada container.

---

### Questão 02 (1,0 ponto)
Em um servidor em produção, o administrador precisa acompanhar em tempo real o percentual de uso de processador (CPU), memória consumida e tráfego de entrada/saída de rede de todos os containers ativos. Qual comando deve ser usado?
- ( A ) `docker stats`
- ( B ) `docker metrics --live`
- ( C ) `docker inspect --top`
- ( D ) `docker top -a`

---

### Questão 03 (1,0 ponto)
Ao inspecionar um container que parou de funcionar de forma inesperada, constatou-se que seu código de saída foi **`Exit Code: 137`** e a flag `.State.OOMKilled` estava marcada como `true`. Qual é o significado técnico dessa situação?
- ( A ) A aplicação tentou usar mais memória RAM do que o limite permitido e foi encerrada pelo Out-Of-Memory Killer do sistema operacional.
- ( B ) O container sofreu um ataque DDoS e teve sua porta 80 encerrada.
- ( C ) Ocorreu erro de permissão no arquivo `index.html`.
- ( D ) O tempo de expiração da licença do Docker venceu.

---

### Questão 04 (1,0 ponto)
Qual é o objetivo principal da utilização de **Multi-stage Builds** na criação de imagens com Dockerfile?
- ( A ) Separar as etapas de compilação/construção da imagem final de produção, gerando imagens enxutas, leves e seguras sem ferramentas de desenvolvimento desnecessárias.
- ( B ) Permitir que o Docker execute mais de um sistema operacional na mesma máquina simultaneamente.
- ( C ) Fazer com que o container rode 10 vezes mais rápido na memória RAM.
- ( D ) Evitar o uso do comando `docker compose down`.

---

### Questão 05 (1,0 ponto)
Qual risco de segurança é mitigado ao configurar explicitamente uma instrução como `USER appuser` (usuário não-root) no `Dockerfile`?
- ( A ) Impede que a CPU esquente durante o processamento de dados.
- ( B ) Evita que um invasor, ao explorar uma falha na aplicação dentro do container, obtenha privilégios de `root` (UID 0) com potencial de comprometer o sistema operacional hospedeiro.
- ( C ) Faz com que a imagem baixe automaticamente as atualizações do Windows Update.
- ( D ) Impede que outros desenvolvedores visualizem o código-fonte via `git log`.

---

### Questão 06 (1,0 ponto)
Um analista de infraestrutura precisa enviar uma imagem recém-gerada `api-loja:2.0` para um Container Registry corporativo localizado em `registry.empresa.com:5000`. Quais comandos devem ser executados?
- ( A ) `docker tag api-loja:2.0 registry.empresa.com:5000/api-loja:2.0` seguido de `docker push registry.empresa.com:5000/api-loja:2.0`
- ( B ) `docker push api-loja:2.0 -> registry.empresa.com:5000`
- ( C ) `docker upload --server registry.empresa.com:5000 api-loja:2.0`
- ( D ) `docker commit api-loja:2.0 registry.empresa.com:5000`

---

### Questão 07 (1,0 ponto)
Sobre os mecanismos de persistência no Docker, analise as afirmativas:
I. No **Bind Mount** (`-v /opt/dados:/data`), o diretório montado reside em um caminho explícito do sistema de arquivos do host.  
II. No **Named Volume** (`-v volume_app:/data`), o Docker gerencia o local de armazenamento físico internamente em `/var/lib/docker/volumes/`.  
III. Tanto o Bind Mount quanto o Named Volume mantêm os dados preservados caso o container seja removido via `docker rm`.

Está(ão) correta(s):
- ( A ) Apenas a I.
- ( B ) Apenas a II.
- ( C ) I, II e III.
- ( D ) Nenhuma das afirmativas.

---

### Questão 08 (1,0 ponto)
Por que a presença de um arquivo `.dockerignore` bem configurado é considerada uma prática indispensável no desenvolvimento com Docker?
- ( A ) Porque impede que arquivos pesados ou sensíveis (ex: pastas locais de dependências, arquivos `.env` com senhas, diretórios `.git`) sejam enviados ao daemon durante o build da imagem.
- ( B ) Porque evita que o container reinicie caso a rede caia.
- ( C ) Porque desativa o firewall do sistema operacional Linux.
- ( D ) Porque formata o disco rígido caso ocorra um erro de build.

---

### Questão 09 (1,0 ponto)
Para listar todos os containers existentes na máquina host, incluindo aqueles que estão parados, pausados ou finalizados com erro, utiliza-se:
- ( A ) `docker run --list`
- ( B ) `docker ps -a`
- ( C ) `docker inspect --all`
- ( D ) `docker status`

---

### Questão 10 (1,0 ponto)
Qual é o papel da diretiva `HEALTHCHECK` em um container?
- ( A ) Monitorar e validar ativamente se a aplicação interna está operando e respondendo com sucesso, permitindo ao orquestrador saber o estado real do serviço além do status de processo rodando.
- ( B ) Criar relatórios em formato PDF sobre a vida útil dos pentes de memória.
- ( C ) Fazer download automático de antivírus para dentro do container.
- ( D ) Impedir a edição de arquivos dentro de bind mounts.
