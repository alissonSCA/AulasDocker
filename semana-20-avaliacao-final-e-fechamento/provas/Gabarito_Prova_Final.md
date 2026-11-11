# Gabarito Oficial Comentado — Avaliação Final da Disciplina (AP3)
**Curso:** Técnico em Informática  
**Disciplina:** Docker e Administração de Sistemas  
**Professor:** Alisson Sampaio de Carvalho Alencar  
**Uso Exclusivo do Professor — Não Distribuir aos Alunos**

---

## 1. Tabela Resumo das Respostas

| Questão | Resposta — Versão A | Resposta — Versão B | Conteúdo Avaliado | Dificuldade |
|:---:|:---:|:---:|---|---|
| **01** | **B** | **B** | Monitoramento (`docker stats`) / Topologia e Isolamento de Redes | Fácil |
| **02** | **A** | **A** | Multi-stage Builds e Otimização / Monitoramento (`docker stats`) | Média |
| **03** | **B** | **A** | Troubleshooting: Exit Code 137 / OOMKilled | Média |
| **04** | **B** | **A** | Topologia de Redes e Isolamento / Multi-stage Builds | Média |
| **05** | **B** | **B** | Segurança em Containers: Usuário `USER` non-root | Fácil |
| **06** | **A** | **A** | Distribuição de Imagens e Registries Privados | Fácil |
| **07** | **B** | **C** | Persistência: Bind Mount vs Named Volume | Fácil |
| **08** | **B** | **A** | Healthcheck / Boas práticas com `.dockerignore` | Média |
| **09** | **B** | **B** | Gerenciamento de containers: `docker ps -a` | Muito Fácil |
| **10** | **B** | **A** | Segurança com `.dockerignore` / Healthchecks | Fácil |

---

## 2. Justificativas e Comentários Pedagógicos (Versão A)

- **Questão 01 — Resposta: B**  
  *Justificativa:* O comando `docker stats` exibe em tempo real o fluxo contínuo de consumo de recursos computacionais (CPU%, Memória utilizada, limites de memória, I/O de rede e de bloco) de todos os containers ativos.

- **Questão 02 — Resposta: A**  
  *Justificativa:* O padrão Multi-stage utiliza múltiplos `FROM` em um mesmo Dockerfile; ao utilizar `COPY --from=compilador`, copia-se exclusivamente o binário gerado para a imagem final leve (`alpine`), descartando o compilador Go e todo o ambiente de build.

- **Questão 03 — Resposta: B**  
  *Justificativa:* O código de saída 137 indica que o processo foi morto com o sinal 9 (`SIGKILL` = 128 + 9). Acompanhado de `OOMKilled: true`, confirma que o subsistema cgroups do kernel Linux encerrou o container por extrapolar o limite de memória RAM definido.

- **Questão 04 — Resposta: B**  
  *Justificativa:* Para que o banco permaneça isolado do proxy reverso, criam-se duas bridges: o proxy acessa apenas `frontend-net`, o banco acessa apenas `backend-net`, e a API (intermediária) participa de ambas, agindo como ponte autorizada.

- **Questão 05 — Resposta: B**  
  *Justificativa:* Containers que executam como `root` compartilham o mesmo UID 0 com o kernel da máquina hospedeira. O uso de um usuário sem privilégios (`USER non-root`) é um princípio básico de defesa em profundidade (least privilege).

- **Questão 06 — Resposta: A**  
  *Justificativa:* Para enviar uma imagem a um registry privado ou customizado, o padrão da especificação OCI exige incluir o host e a porta no namespace da tag (`docker tag <imagem> <host:porta>/<imagem>:<tag>`) antes de executar o `docker push`.

- **Questão 07 — Resposta: B**  
  *Justificativa:* A forma 1 utiliza um caminho explícito do host (`/home/alisson/...`), sendo um Bind Mount. A forma 2 utiliza um identificador simples (`volume_dados`), sendo um Named Volume gerenciado em `/var/lib/docker/volumes`.

- **Questão 08 — Resposta: B**  
  *Justificativa:* O `HEALTHCHECK` executa uma instrução (ex: `curl -f http://localhost/` ou `pg_isready`) para atestar se o software interno está atendendo e respondendo, não se limitando apenas à existência do processo no SO.

- **Questão 09 — Resposta: B**  
  *Justificativa:* `docker ps` exibe apenas containers em execução. A flag `-a` (`--all`) inclui containers finalizados (`Exited`), mortos ou pausados.

- **Questão 10 — Resposta: B**  
  *Justificativa:* O `.dockerignore` atua como o `.gitignore`, filtrando arquivos desnecessários antes do envio do contexto de build para o daemon, acelerando o processo e evitando vazamento acidental de chaves, credenciais e diretórios locais.

---

## 3. Justificativas e Comentários Pedagógicos (Versão B)

- **Questão 01 — Resposta: B** (Isolamento de redes em camadas: duas bridges com a API conectada em ambas).
- **Questão 02 — Resposta: A** (`docker stats` para monitoramento em tempo real).
- **Questão 03 — Resposta: A** (Exit Code 137 associado a `OOMKilled` por estouro de memória RAM).
- **Questão 04 — Resposta: A** (Conceito e objetivo do Multi-stage Build).
- **Questão 05 — Resposta: B** (Mitigação de riscos com usuário non-root em containers).
- **Questão 06 — Resposta: A** (Comandos `docker tag` e `docker push` apontando para o host do registry).
- **Questão 07 — Resposta: C** (Todas as 3 afirmativas sobre Bind Mount e Named Volume estão corretas).
- **Questão 08 — Resposta: A** (Importância de `.dockerignore` para segurança e desempenho do build).
- **Questão 09 — Resposta: B** (`docker ps -a` para listar todos os containers).
- **Questão 10 — Resposta: A** (Papel do `HEALTHCHECK` para medir a prontidão e saúde real do container).
