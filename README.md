# AulasDocker — Disciplina Completa de Docker, Linux & DevOps

Materiais de aula para uma disciplina semestral completa de **Docker e Administração de Sistemas Linux / DevOps** em um curso técnico em informática (20 semanas de aula, com 2 encontros de 2 horas por semana, totalizando **40 encontros e 80 horas de carga horária**).

O repositório é estruturado em pastas semanais sequenciais (`semana-01` a `semana-20`), contendo slides em PDF (formato 16:9), roteiros práticos, laboratórios com Docker-in-Docker (10 VMs por turma), manifestos do Docker Compose, quizzes Kahoot interativos e as avaliações oficiais impressas (AP1, AP2 e AP3/Prova Final, todas com versões A/B e gabaritos comentados).

---

## Estrutura Semanal do Curso (20 Semanas)

### Módulo 1: Fundamentos de Linux, SSH e Primeiro Contato com Docker
| Pasta | Conteúdo & Objetivos | Slides / Material |
|---|---|:---:|
| [`semana-01-introducao-ao-linux/`](semana-01-introducao-ao-linux) | Apresentação da disciplina, história, kernel Linux, distribuições e primeiro contato com o terminal. | `Slides_Semana_01_Introducao_Linux.pdf` |
| [`semana-02-comandos-linux-e-terminal/`](semana-02-comandos-linux-e-terminal) | Árvore de diretórios (FHS), navegação (`cd`, `ls`), manipulação de arquivos, permissões (`chmod`) e editor `nano`. | `Slides_Semana_02_Comandos_Linux.pdf` |
| [`semana-03-docker-ssh-lab/`](semana-03-docker-ssh-lab) | **Operação Nexus**: Prática de comandos Linux investigando pistas e conexão remota via SSH em 10 VMs. | `Slides_Semana_03_SSH_Nexus.pdf`<br>`OPERAÇÃO NEXUS.pdf` |
| [`semana-04-aula-teorica-docker-linux/`](semana-04-aula-teorica-docker-linux) | Teoria de conteinerização: Virtualização tradicional vs Containers, arquitetura do Docker daemon. | `Fundamentos_Docker_Linux.pdf`<br>`Fundamentos_Docker_Linux.pptx` |
| [`semana-05-docker-intro-lab/`](semana-05-docker-intro-lab) | **Primeiro Contato com Docker**: Instalação, daemon, `hello-world`, execução de Nginx e portas com `-d -p -v`. | `Slides_Semana_05_Docker_Intro.pdf`<br>`Aula_Docker_Intro_Briefing.pdf` |
| [`semana-06-gerenciamento-e-ciclo-de-vida/`](semana-06-gerenciamento-e-ciclo-de-vida) | Ciclo de vida e estados de containers (`run`, `stop`, `start`, `rm`), `docker exec` interativo, logs e limpeza. | `Slides_Semana_06_Ciclo_De_Vida.pdf` |

### Módulo 2: Persistência de Dados e 1ª Avaliação Oficial (AP1)
| Pasta | Conteúdo & Objetivos | Slides / Material |
|---|---|:---:|
| [`semana-07-docker-volumes-lab/`](semana-07-docker-volumes-lab) | **Volumes: Provando a Persistência**: Sem volume vs Bind Mount vs Named Volume em 10 VMs. | `Slides_Volumes.pdf`<br>`Slides_Volumes.pptx` |
| [`semana-08-prova-escrita-volumes/`](semana-08-prova-escrita-volumes) | Fixação de persistência e aplicação de prova escrita objetiva de 20 questões sobre volumes. | `Slides_Semana_08_Revisao_Volumes.pdf`<br>`Prova_Escrita_Volumes.pdf` |
| [`semana-09-revisao-e-ap1/`](semana-09-revisao-e-ap1) | **1º Bloco de Avaliação: AP1**: Aula de revisão geral com slides, simulado e **Avaliação Periódica 1 (Provas A/B e Gabarito)**. | `Slides_Revisao.pdf`<br>`Prova_A.pdf` / `Prova_B.pdf` |

### Módulo 3: Construção e Versionamento de Imagens (Dockerfile)
| Pasta | Conteúdo & Objetivos | Slides / Material |
|---|---|:---:|
| [`semana-10-aula-dockerfile/`](semana-10-aula-dockerfile) | Teoria de Dockerfile (`FROM`, `RUN`, `COPY`, `EXPOSE`, `CMD`, `WORKDIR`, `ENV`), camadas e cache + **Kahoot 1 (30 questões)**. | `Slides_Dockerfile.pdf`<br>`Quiz_Kahoot_Dockerfile.pdf` |
| [`semana-11-docker-build-lab/`](semana-11-docker-build-lab) | **Laboratório de Dockerfile**: Construção da própria imagem, publicação do site da equipe e versionamento `v1` para `v2`. | `Slides_Dockerfile.pdf`<br>`Atividade_Pratica.pdf` |
| [`semana-12-atividade-dockerfile/`](semana-12-atividade-dockerfile) | Atividade escrita de fixação (9 partes com gabarito) + **Kahoot 2 (33 questões)** focado em erros de build e cache. | `Slides_Semana_12_Pratica_Dockerfile.pdf`<br>`Atividade_Dockerfile.pdf` |
| [`semana-13-consolidacao-e-boas-praticas-build/`](semana-13-consolidacao-e-boas-praticas-build) | `docker history`, cache e `.dockerignore` + **atividade prática de otimização** e tira-dúvidas do bloco Dockerfile. | `Slides_Semana_13_Otimizacao_Build.pdf` |

### Módulo 4: Redes, Orquestração e 2ª Avaliação Oficial (AP2)
| Pasta | Conteúdo & Objetivos | Slides / Material |
|---|---|:---:|
| [`semana-14-redes-docker/`](semana-14-redes-docker) | Drivers bridge, host e none; isolamento e DNS embutido + **Kahoot de Redes (20 questões)**. | `Slides_Semana_14_Redes_Docker.pdf`<br>`kahoot-redes.md` |
| [`semana-15-docker-compose/`](semana-15-docker-compose) | Compose básico (YAML, serviços, portas, redes, volumes) e stack Web + PostgreSQL. | `Slides_Semana_15_Docker_Compose.pdf`<br>`lab-compose/` |
| [`semana-16-compose-avancado-e-ap2/`](semana-16-compose-avancado-e-ap2) | `healthcheck`, `depends_on`, `.env`, `build:` + **atividade "encontre o erro"** e Kahoot de revisão (25 q.). Provas da AP2 em `provas/`. | `Slides_Semana_16_Compose_Avancado_AP2.pdf`<br>`provas/Prova_AP2_A.md` (e B) |

### Módulo 5: DevOps, Segurança, Troubleshooting e Avaliação Final (AP3)
| Pasta | Conteúdo & Objetivos | Slides / Material |
|---|---|:---:|
| [`semana-17-multi-stage-e-seguranca/`](semana-17-multi-stage-e-seguranca) | 📝 **AP2** · Multi-stage builds e hardening (usuário non-root, tags fixas, `scratch`). | `Slides_Semana_17_MultiStage_Seguranca.pdf`<br>`exemplos/` |
| [`semana-18-registries-e-distribuicao/`](semana-18-registries-e-distribuicao) | Tags, Docker Hub e registry privado (`registry:2`) + Kahoot 03. | `Slides_Semana_18_Registries_Distribuicao.pdf`<br>`lab-registry/` |
| [`semana-19-troubleshooting-e-projeto/`](semana-19-troubleshooting-e-projeto) | Troubleshooting ("Caça ao Bug", 6 defeitos) + lançamento do 🎤 **Trabalho Final**. | `Slides_Semana_19_Troubleshooting_Projeto.pdf` |
| [`semana-20-avaliacao-final-e-fechamento/`](semana-20-avaliacao-final-e-fechamento) | 📝 **Avaliação Final AP3 (Provas A/B e Gabarito)** + encerramento. | `Slides_Semana_20_Avaliacao_Final.pdf`<br>`provas/Prova_Final_A.md` (e B) |

### 🎤 Trabalho Final
| Pasta | Conteúdo & Objetivos | Slides / Material |
|---|---|:---:|
| [`trabalho-final/`](trabalho-final) | **Equipes de 2 a 4, até 11/12/2026.** Cinco sistemas Django prontos (AnimeList, Pokédex & Times, Fã-clube Musical, Álbum de Figurinhas, Gacha Quest) para implantar com Docker (app e PostgreSQL em containers separados, numa rede própria), com **backup completo agendado no crontab de madrugada**, **cópia no Google Drive (rclone)** e **restore completo**. Guias, rubrica e roteiro da apresentação. | `Slides_Trabalho_Final.pdf`<br>`projetos/` |

Cronograma detalhado das 30 h finais: [`PLANO_CRONOGRAMA_30H.md`](PLANO_CRONOGRAMA_30H.md). Os materiais dos módulos 3 (a partir de `semana-13`), 4 e 5 não dependem de datas: cada pasta traz as atividades com o resultado esperado de cada passo.

---

## Laboratórios

- **Do Módulo 1 até o Build Lab:** técnica de **Docker-in-Docker** (containers em modo `privileged` simulando uma VM por equipe), com SSH nas portas `2201` a `2210` (usuários `team01` a `team10`) e HTTP nas faixas `8301-8310` (Intro), `8401-8410` (Build) e `8501-8510` (Volumes).
- **A partir da consolidação de Dockerfile (`semana-13` em diante):** cada equipe usa **o próprio computador Linux com Docker instalado**. Não há convenção de portas entre equipes; as atividades usam `localhost`. A preparação dos computadores (instalação, grupo `docker` e imagens para baixar antes) está em [`PREPARACAO_LABORATORIO.md`](PREPARACAO_LABORATORIO.md).

---

## Autor
**Alisson Sampaio de Carvalho Alencar**  
Curso Técnico em Informática
