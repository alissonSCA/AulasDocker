# Rubrica de Avaliação — Projeto Prático Integrador

**Equipe:** ________________________________________ **Integrantes:** __________________________________  
**Nota Total:** ________ / 10,0 pontos  

---

| Critério Técnico | Peso | Descrição do Nível Esperado | Nota Obtida |
|---|:---:|---|:---:|
| **1. Dockerfile & Otimização** | 2,0 pts | Dockerfile bem estruturado, uso eficiente de cache, imagem final leve (Multi-stage ou Alpine) e presença de `.dockerignore`. | _____ / 2,0 |
| **2. Segurança e Privilégios** | 1,5 pts | Container da aplicação executando sob usuário sem privilégios (`USER non-root`), sem credenciais hardcoded no Dockerfile. | _____ / 1,5 |
| **3. Arquitetura de Redes & Isolamento** | 2,0 pts | Separação correta em pelo menos duas redes (`publica` e `privada`). Banco de dados inacessível externamente e comunicando-se por DNS interno. | _____ / 2,0 |
| **4. Persistência de Dados** | 1,5 pts | Uso correto de Named Volume no banco. Dados sobrevivem à execução de `docker compose down` e posterior `docker compose up -d`. | _____ / 1,5 |
| **5. Orquestração com Compose & .env** | 1,5 pts | Manifesto `docker-compose.yml` sem erros sintáticos, uso de variáveis de ambiente com arquivo `.env` e `.env.example`, dependência com `depends_on`. | _____ / 1,5 |
| **6. Demonstração Prática & Domínio** | 1,5 pts | Aplicação subindo com comando único (`docker compose up -d --build`), domínio das respostas nas perguntas feitas pelo professor durante a banca. | _____ / 1,5 |

---

### Observações do Professor:
____________________________________________________________________________________________________  
____________________________________________________________________________________________________  
____________________________________________________________________________________________________
