# Gabarito Oficial Comentado — Avaliação Periódica 2 (AP2)
**Curso:** Técnico em Informática  
**Disciplina:** Docker e Administração de Sistemas  
**Professor:** Alisson Sampaio de Carvalho Alencar  
**Uso Exclusivo do Professor — Não Distribuir aos Alunos**

---

## 1. Tabela Resumo das Respostas

| Questão | Resposta — Versão A | Resposta — Versão B | Conteúdo Avaliado | Dificuldade |
|:---:|:---:|:---:|---|---|
| **01** | **B** | **B** | Volumes (Named vs Bind Mount) / DNS de Redes | Fácil |
| **02** | **B** | **A** | Dockerfile: Otimização de Camadas e Cache / Volumes | Média |
| **03** | **B** | **C** | Redes Docker: Resolução DNS entre containers / RUN vs CMD | Fácil |
| **04** | **B** | **B** | Redes Docker: Bridge Padrão vs Customizada / Cache de Build | Média |
| **05** | **B** | **B** | Docker Compose: Volumes (Bind Mount) / Portas internas | Fácil |
| **06** | **B** | **A** | Docker Compose: Ciclo de vida (`down` vs `down -v`) | Fácil |
| **07** | **B** | **B** | Dockerfile: `RUN` (build) vs `CMD` (runtime) / Bind Mount Compose | Fácil |
| **08** | **B** | **B** | Docker Compose: Comportamento da flag `depends_on` | Média |
| **09** | **B** | **B** | Docker Compose: Arquivo `.env` e segurança de credenciais | Fácil |
| **10** | **C** | **A** | Redes Docker: Driver `none` e isolamento completo | Fácil |

---

## 2. Justificativas e Comentários Pedagógicos (Versão A)

- **Questão 01 — Resposta: B**  
  *Justificativa:* Sintaxe `-v nome_do_volume:/caminho/no/container` sem barra inicial (`/`) ou caminho relativo (`./`) caracteriza um **Named Volume** gerenciado pelo Docker, com ciclo de vida independente do container.
  
- **Questão 02 — Resposta: B**  
  *Justificativa:* O Docker analisa o checksum das instruções para reutilizar o cache. Ao isolar o `requirements.txt` e o `pip install`, alterações posteriores em arquivos de código (`COPY . .`) não forçam o download repetido de todas as dependências da aplicação.

- **Questão 03 — Resposta: B**  
  *Justificativa:* Em qualquer rede bridge criada pelo usuário (`docker network create`), o DNS interno do Docker mapeia o nome do container para o seu IP privado na rede. Portas não precisam ser publicadas para comunicação container-container.

- **Questão 04 — Resposta: B**  
  *Justificativa:* A bridge padrão (`bridge`) não tem DNS habilitado por motivos de compatibilidade histórica (exigia flags legadas como `--link`). Já as bridges customizadas possuem resolução automática ativa.

- **Questão 05 — Resposta: B**  
  *Justificativa:* A sintaxe `./site:/usr/share/nginx/html` referencia um caminho relativo da máquina hospedeira, caracterizando um Bind Mount.

- **Questão 06 — Resposta: B**  
  *Justificativa:* O comando `docker compose down` interrompe e remove containers, redes e interfaces criadas, preservando os named volumes. Para apagar os volumes seria necessário passar a flag destrutiva `-v`.

- **Questão 07 — Resposta: B**  
  *Justificativa:* `RUN` executa comandos durante o `docker build` (criando uma nova camada imutável na imagem). `CMD` define o executável padrão que será acionado quando o container for instanciado (`docker run`).

- **Questão 08 — Resposta: B**  
  *Justificativa:* A diretiva `depends_on` básica controla apenas a ordem de subida dos containers no Docker daemon. Para aguardar a prontidão real da aplicação interna (porta ouvindo e banco aceitando conexões), é necessário combinar com `healthcheck` e `condition: service_healthy`.

- **Questão 09 — Resposta: B**  
  *Justificativa:* O arquivo `.env` permite separar credenciais, tokens e parâmetros do manifesto `docker-compose.yml`, evitando o vazamento acidental de credenciais em repositórios de código.

- **Questão 10 — Resposta: C**  
  *Justificativa:* O driver de rede `none` desabilita todas as interfaces de rede do container, mantendo apenas a interface de loopback interna (`127.0.0.1`), sendo indicado para tarefas estritamente isoladas (ex: processamento seguro de arquivos em sandbox).

---

## 3. Justificativas e Comentários Pedagógicos (Versão B)

- **Questão 01 — Resposta: B** (Mesma fundamentação sobre bridge customizada vs padrão).
- **Questão 02 — Resposta: A** (Mesma fundamentação sobre Named Volume em `mysql-db`).
- **Questão 03 — Resposta: C** (Fundamentação sobre `RUN` no build e `CMD` no runtime).
- **Questão 04 — Resposta: B** (Fundamentação sobre cache de dependências Node.js no Dockerfile).
- **Questão 05 — Resposta: B** (Comunicação direta via DNS pelo nome do container sem `-p` obrigatório no host).
- **Questão 06 — Resposta: A** (`docker compose down` preserva volumes; `-v` destrói).
- **Questão 07 — Resposta: B** (Caminho relativo `./codigo` indica Bind Mount).
- **Questão 08 — Resposta: B** (Finalidade do arquivo `.env` para gestão de variáveis e segredos).
- **Questão 09 — Resposta: B** (`depends_on` controla ordem de início, não estado interno de prontidão).
- **Questão 10 — Resposta: A** (Driver `none` para isolamento total de rede).
