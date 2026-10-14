#!/bin/bash
# Mostra rapidamente o Dockerfile e o index.html que cada equipe deixou
# pronto. Roda no HOST (a máquina onde os containers estão), não
# precisa dos containers ativos nem de SSH: ./workspace/teamNN é volume
# montado, então o conteúdo já está no host.
#
# Uso: ./scripts/revisar_imagens.sh

cd "$(dirname "$0")/.." || exit 1

for n in $(seq -w 1 10); do
    dir="workspace/team${n}"
    echo "==================== Equipe ${n} ===================="

    if [ -f "$dir/Dockerfile" ]; then
        echo "--- Dockerfile ---"
        cat "$dir/Dockerfile"
        echo
    else
        echo "(sem Dockerfile ainda — equipe não chegou a essa etapa)"
    fi

    if [ -f "$dir/index.html" ]; then
        echo "--- index.html ---"
        cat "$dir/index.html"
    else
        echo "(sem index.html ainda)"
    fi
    echo
done
