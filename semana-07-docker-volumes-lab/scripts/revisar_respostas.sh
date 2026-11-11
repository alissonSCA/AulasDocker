#!/bin/bash
# Mostra rapidamente o respostas.txt que cada equipe deixou em
# ~/entrega. Roda no HOST (a máquina onde os containers estão), não
# precisa dos containers ativos nem de SSH: ./workspace/teamNN é volume
# montado, então o conteúdo já está no host.
#
# Uso: ./scripts/revisar_respostas.sh

cd "$(dirname "$0")/.." || exit 1

for n in $(seq -w 1 10); do
    dir="workspace/team${n}"
    echo "==================== Equipe ${n} ===================="

    if [ -f "$dir/respostas.txt" ]; then
        echo "--- respostas.txt ---"
        cat "$dir/respostas.txt"
    else
        echo "(sem respostas.txt ainda — equipe não salvou a entrega)"
    fi
    echo
done
