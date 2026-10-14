#!/bin/bash
set -e

# Script para criar o usuário da equipe (roda como entrypoint, toda vez
# que o container sobe).
TEAM_NUMBER=${TEAM_NUMBER:-01}
TEAM_USER="team${TEAM_NUMBER}"
TEAM_PASSWORD=${TEAM_PASSWORD:-"team${TEAM_NUMBER}pass"}

if ! id -u ${TEAM_USER} > /dev/null 2>&1; then
    echo "Criando usuário: ${TEAM_USER}"
    useradd -m -s /bin/bash ${TEAM_USER}
    echo "${TEAM_USER}:${TEAM_PASSWORD}" | chpasswd
    usermod -aG sudo ${TEAM_USER}

    # sudo sem senha: mesma decisão do docker-intro-lab e do
    # docker-build-lab — cada equipe só tem acesso à própria VM
    # (container isolado), então o risco fica contido ali dentro, e o
    # tempo de aula é curto.
    echo "${TEAM_USER} ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/${TEAM_USER}
    chmod 440 /etc/sudoers.d/${TEAM_USER}

    # ~/entrega é a pasta onde a equipe salva o resultado final da
    # atividade (respostas.txt) — é volume montado no host
    # (./workspace/teamNN), então sobrevive mesmo que o container da VM
    # seja recriado. Começa vazia: o conteúdo é o que a equipe produzir
    # durante a aula.
    mkdir -p /home/${TEAM_USER}/entrega
    chown -R ${TEAM_USER}:${TEAM_USER} /home/${TEAM_USER}

    echo 'export PS1="\u@\h:\w\$ "' >> /home/${TEAM_USER}/.bashrc
    echo 'alias ll="ls -la"' >> /home/${TEAM_USER}/.bashrc
    chown ${TEAM_USER}:${TEAM_USER} /home/${TEAM_USER}/.bashrc
fi

# Garante que ~/entrega exista mesmo se o usuário já existia de um boot
# anterior (por exemplo, container recriado no meio do curso) — sem
# mexer em nada que a equipe já tenha escrito lá (volume persistente).
mkdir -p /home/${TEAM_USER}/entrega
chown -R ${TEAM_USER}:${TEAM_USER} /home/${TEAM_USER}/entrega

mkdir -p /var/log/${TEAM_USER}
chown ${TEAM_USER}:${TEAM_USER} /var/log/${TEAM_USER} 2>/dev/null || true

echo "Usuário ${TEAM_USER} configurado com sucesso!"
