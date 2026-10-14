#!/bin/bash
# destruir_ambiente.sh — desmonta COMPLETAMENTE o laboratório
# docker-volumes-lab depois da aula.
#
# O ambiente (10 VMs em container, redes e volumes de Docker-in-Docker)
# existe só para a prática em sala. Depois da aula ele deve ser
# destruído — não faz sentido deixar 10 containers privileged rodando
# indefinidamente na máquina.
#
# O que este script remove:
#   - os containers das 10 equipes;
#   - a rede "lab-network" (deste projeto — o nome é reaproveitado por
#     outros laboratórios, mas cada um em seu próprio projeto Compose,
#     então não há conflito);
#   - os volumes nomeados teamNN_docker_data (o "disco" do Docker
#     aninhado de cada equipe, incluindo os volumes NOMEADOS que cada
#     equipe criou dentro da própria VM durante a Parte 3 da atividade —
#     esses ficam "dentro" do teamNN_docker_data, então somem junto);
#   - a imagem docker-volumes-lab:latest construída localmente.
#
# O que este script NÃO remove por padrão:
#   - a pasta workspace/teamNN (a entrega de cada equipe, com
#     respostas.txt) — é o "resultado" da aula, então fica preservado
#     para você revisar com ./scripts/revisar_respostas.sh depois. Use
#     --purge-workspace se também quiser apagar isso (por exemplo,
#     antes de reusar o laboratório numa turma nova).
#
# Uso:
#   ./scripts/destruir_ambiente.sh                     # remove só o ambiente Docker
#   ./scripts/destruir_ambiente.sh --purge-workspace    # também apaga workspace/*
#   ./scripts/destruir_ambiente.sh -y                   # não pergunta confirmação
#   ./scripts/destruir_ambiente.sh -y --purge-workspace # combina as duas opções

set -euo pipefail

cd "$(dirname "$0")/.."

PURGE_WORKSPACE=0
SKIP_CONFIRM=0
for arg in "$@"; do
    case "$arg" in
        --purge-workspace) PURGE_WORKSPACE=1 ;;
        -y|--yes) SKIP_CONFIRM=1 ;;
        *)
            echo "Opção desconhecida: $arg"
            echo "Uso: $0 [--purge-workspace] [-y]"
            exit 1
            ;;
    esac
done

echo "============================================================"
echo " Destruir ambiente: docker-volumes-lab"
echo "============================================================"
echo "Isto vai parar e remover:"
echo "  - todos os containers das 10 equipes"
echo "  - a rede lab-network (deste projeto)"
echo "  - os 10 volumes teamNN_docker_data"
echo "  - a imagem docker-volumes-lab:latest"
if [ "$PURGE_WORKSPACE" -eq 1 ]; then
    echo "  - o conteúdo de workspace/teamNN (a entrega de cada equipe)"
else
    echo "workspace/teamNN NÃO será apagado (use --purge-workspace para isso também)."
fi
echo

if [ "$SKIP_CONFIRM" -ne 1 ]; then
    read -r -p "Confirma a destruição do ambiente? (s/N) " resp
    case "$resp" in
        s|S|sim|SIM) ;;
        *) echo "Cancelado."; exit 0 ;;
    esac
fi

echo
echo ">> Derrubando containers, rede e volumes..."
docker compose down -v --remove-orphans

echo ">> Removendo a imagem docker-volumes-lab:latest..."
docker rmi docker-volumes-lab:latest 2>/dev/null || echo "   (imagem já não existia)"

if [ "$PURGE_WORKSPACE" -eq 1 ]; then
    echo ">> Apagando workspace/*..."
    rm -rf workspace/*
fi

echo
echo "Ambiente docker-volumes-lab destruído."
