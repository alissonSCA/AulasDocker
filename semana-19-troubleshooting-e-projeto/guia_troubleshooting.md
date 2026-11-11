# Guia Prático de Monitoramento e Troubleshooting no Docker

## 1. Monitoramento em Tempo Real

### Consumo de CPU e Memória
```bash
# Visualiza o consumo de CPU, memória, I/O e rede de todos os containers ativos
sudo docker stats

# Exibe apenas os campos principais sem travar o terminal (snapshot único)
sudo docker stats --no-stream --format "table {{.Name}}\t{{.CPUPerc}}\t{{.MemUsage}}\t{{.NetIO}}"
```

### Visualizando Processos Internos
```bash
# Exibe a lista de processos que estão executando dentro do container
sudo docker top <nome_do_container>
```

---

## 2. Inspeção Detalhada com `docker inspect`

### Filtrando Dados Específicos com Formatação Go Template:
```bash
# Descobre o endereço IP de um container na sua rede bridge
sudo docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' <container>

# Verifica o código de saída (ExitCode) de um container finalizado
sudo docker inspect -f '{{.State.ExitCode}}' <container>

# Verifica se o container foi morto por falta de memória (OOMKilled)
sudo docker inspect -f '{{.State.OOMKilled}}' <container>

# Checa o status do healthcheck
sudo docker inspect -f '{{.State.Health.Status}}' <container>
```

---

## 3. Diagnóstico de Erros Comuns

| Código / Sintoma | Causa Mais Provável | Como Resolver |
|---|---|---|
| **Exit Code 0** | O processo terminou normalmente com sucesso. | Normal para tarefas batch. Se for um servidor web, certifique-se de que o executável não foi para background (ex: `nginx -g 'daemon off;'`). |
| **Exit Code 1** | Falha de execução na aplicação ou script interno. | Rodar `docker logs <container>` para ler o rastreamento de pilha (stack trace) ou erro retornado pelo código. |
| **Exit Code 137** | **OOMKilled (Out Of Memory)** ou processo morto por sinal `SIGKILL` (9 + 128 = 137). | Aumentar o limite de memória com `--memory` ou verificar memory leaks na aplicação. Confirmar com `docker inspect -f '{{.State.OOMKilled}}'`. |
| **Exit Code 127** | Comando ou binário não encontrado dentro do container (`Command not found`). | Verificar a variável `PATH`, a ortografia do executável no `CMD`/`ENTRYPOINT` ou dependências de bibliotecas ausentes em imagens Alpine. |
| **Container reinicia sem parar (CrashLoop)** | O processo falha logo após iniciar e a política `restart: always` força o reinício. | Pausar a reinicialização automática (`docker update --restart=no <container>`), ler os logs com `docker logs --tail 50 <container>` e inspecionar com `docker inspect`. |
| **Network unreachable / Host não encontrado** | Containers em redes diferentes ou erro de digitação no nome do serviço/container. | Inspecionar a rede com `docker network inspect <rede>` e verificar se ambos os containers aparecem listados sob a mesma sub-rede. |
