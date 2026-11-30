# Guia: backup no Google Drive com o `rclone` (grátis, sem cartão)

O **rclone** é um programa de linha de comando que copia arquivos para serviços de nuvem, como um `cp` para a nuvem.
Aqui ele vai mandar cada arquivo de backup para o Google Drive da equipe.

## Dá para fazer de graça? Sim

| Pergunta | Resposta |
|---|---|
| Precisa de conta paga? | Não. Uma conta Gmail comum (gratuita) tem 15 GB (divididos com Gmail e Fotos). Cada backup do trabalho tem poucas centenas de KB. |
| Precisa de cartão de crédito? | Não. A API do Google Drive é gratuita e **não exige conta de faturamento**. Se o Google Cloud oferecer "teste gratuito" ou pedir para ativar faturamento, **ignore**: não é necessário. |
| Por que criar um "cliente" no Google Cloud? | O rclone tinha uma chave compartilhada por todos os usuários do mundo, que está sendo **desativada em 2026**. Agora cada um cria a sua (leva uns 10 minutos). |
| Qual conta usar? | Uma **conta Gmail nova, criada só para a equipe** (ex.: `docker.equipe3.turmaA@gmail.com`). Não use a conta pessoal de ninguém nem a do campus (contas institucionais costumam bloquear aplicativos de terceiros). |

> A equipe cria **um Gmail só para o trabalho** e todos usam essa conta. Depois, alguém **compartilha a pasta dos backups**
> com o professor pelo próprio site do Drive. Ao final do semestre, a conta pode ser apagada.

---

## Parte 1 — Criar o cliente no Google Cloud (uma vez só)

Os nomes dos menus mudam de vez em quando; procure pelos termos entre aspas.

1. Acesse **console.cloud.google.com** com a conta Google da equipe e aceite os termos.
2. **Criar projeto**: no seletor de projetos (canto superior esquerdo) → "Novo projeto" → nome `backup-trabalho-docker` → Criar.
   Confira se o projeto novo está selecionado.
3. **Ativar a API**: menu → "APIs e serviços" → "Biblioteca" → pesquise **Google Drive API** → **Ativar**.
4. **Tela de consentimento** ("Google Auth Platform" / "Tela de consentimento OAuth") → "Começar":
   - Nome do app: `rclone-<nome-da-equipe>` · E-mail de suporte: o da equipe
   - Público: **Externo**
   - Dados de contato: o e-mail da equipe → aceite a política → **Criar**
5. **Público** ("Audience") → "Usuários de teste" → **Adicionar** o e-mail da conta da equipe.
6. **Acesso a dados** ("Data access") → "Adicionar ou remover escopos" → marque
   `.../auth/drive.file` → Atualizar → **Salvar**.
   > O `drive.file` só deixa o rclone mexer nos arquivos que **ele mesmo criou**. Seus outros arquivos do Drive ficam
   > fora do alcance. É a menor permissão que resolve o problema.
7. **Clientes** ("Clients" / "Credenciais") → "Criar cliente" → Tipo: **App para computador** ("Desktop app") → Criar.
   **Copie o ID do cliente e a chave secreta** (guarde num lugar seguro, não no Git).
8. **Público** → **Publicar app** → Confirmar. O status passa de "Teste" para "Em produção".

**✅ Resultado esperado:** você tem um *Client ID* (termina em `.apps.googleusercontent.com`) e um *Client secret*.

> **Por que publicar?** Com o app em **"Teste"**, o Google faz a autorização **expirar a cada 7 dias**, e o backup da madrugada
> começa a falhar. Publicado, isso não acontece. Como o escopo é só o `drive.file`, não é preciso pedir verificação ao Google
> (você só vai ver um aviso de "app não verificado" na hora de autorizar, o que é normal num app de uso próprio).
>
> **Não conseguiu publicar?** (botão cinza pedindo página inicial e política de privacidade) Deixe em "Teste" e,
> **antes da apresentação**, renove a autorização com `rclone config reconnect gdrive:`.

---

## Parte 2 — Instalar e configurar o rclone (no computador da equipe)

```bash
sudo -v ; curl https://rclone.org/install.sh | sudo bash     # versão mais nova (recomendado)
# ou: sudo apt install rclone                                # versão do Ubuntu (mais antiga, também funciona)
rclone version
```

Agora crie o "remote" (a conexão com o Drive), que vai se chamar **`gdrive`**:

```
$ rclone config
n) New remote                      → n
name>                              → gdrive
Storage>                           → drive          (digite "drive" ou o número de "Google Drive")
client_id>                         → cole o Client ID
client_secret>                     → cole o Client secret
scope>                             → escolha a opção  drive.file
service_account_file>              → (Enter, vazio)
Edit advanced config?              → n
Use web browser to automatically authenticate?  → y
```

O navegador abre:

1. Escolha a conta da equipe.
2. Aparece **"O Google não verificou este app"** → clique em **Avançado** → **Acessar rclone-<equipe> (não seguro)**.
   É o app que *vocês mesmos* criaram, então é seguro.
3. **Continuar / Permitir** → a página mostra **"Success!"**. Volte ao terminal.

```
Configure this as a Shared Drive?  → n
Keep this "gdrive" remote?         → y
q) Quit config                     → q
```

Por fim, deixe a chave legível só pelo seu usuário (veja a seção de segurança):

```bash
chmod 600 ~/.config/rclone/rclone.conf
```

> **Computador sem navegador** (servidor via SSH)? Em outro computador com rclone e navegador, rode
> `rclone authorize "drive" "<client_id>" "<client_secret>"` e cole o resultado quando o `rclone config`
> perguntar (responda **n** em "Use web browser").

---

## Parte 3 — Testar

```bash
rclone mkdir gdrive:backups-<projeto>                                 # cria a pasta no Drive
rclone copy backups/<arquivo-de-backup>.tar.gz gdrive:backups-<projeto>
rclone ls gdrive:backups-<projeto>
```

**✅ Resultado esperado:** o `rclone ls` mostra o tamanho e o nome do arquivo, e ele aparece em **drive.google.com**,
na pasta `backups-<projeto>`.

---

## Parte 4 — Ligar o envio no `backup.sh` (o `TODO` da equipe)

1. No `.env`, confira `RCLONE_DESTINO=gdrive:backups-<projeto>`.
2. Em `scripts/backup.sh`, na função `enviar_para_drive`, apague a linha do `AVISO ... return 0`,
   descomente as linhas do `rclone` e troque `______` pela variável do `.env` que guarda o destino.
3. Rode `./scripts/backup.sh`.

**✅ Resultado esperado:** a etapa `5/5 Google Drive...` mostra `no Drive agora: N backup(s)`.

O `restore.sh` também usa o rclone: se o arquivo pedido não estiver na pasta `backups/`, ele baixa do Drive sozinho.

---

## Segurança no computador do laboratório

O rclone guarda em `~/.config/rclone/rclone.conf` uma **chave de acesso** ao Drive. Quem copiar esse arquivo consegue
mexer nos backups da equipe, e no laboratório o mesmo usuário do Linux pode ser usado por outras turmas.
Por isso o trabalho usa três proteções e mais dois cuidados:

| Proteção | O que garante |
|---|---|
| **Gmail novo, só da equipe** | Mesmo que a chave vaze, ninguém chega no e-mail, nas fotos ou nos arquivos pessoais de ninguém |
| **Escopo `drive.file`** | A chave só alcança os arquivos que o próprio rclone criou (os backups), não o Drive inteiro |
| **Permissão do arquivo** | `chmod 600 ~/.config/rclone/rclone.conf`: só o seu usuário do Linux lê o arquivo |

**Cuidados:**

- O backup leva o `.env` (com senhas). Por isso a pasta do Drive fica **privada**, compartilhada só com a equipe e o professor,
  e as senhas do `.env` são só deste trabalho (nunca reaproveite uma senha pessoal).
- **Depois da apresentação**, desfaça o acesso:
  ```bash
  rclone config delete gdrive          # apaga a chave do computador do laboratório
  ```
  e, no navegador, em **myaccount.google.com → Segurança → Apps de terceiros com acesso à conta**, remova o app `rclone-<equipe>`
  (ou exclua o projeto no Google Cloud).

**Bônus:** apague os backups com mais de 15 dias também no Drive (`rclone delete "$RCLONE_DESTINO" --min-age 15d`)
ou criptografe os backups antes de enviar (`rclone` tem o tipo de remote `crypt`).

## Problemas comuns

| Sintoma | Causa | Solução |
|---|---|---|
| `didn't find section in config file` | O remote não se chama `gdrive` | `rclone listremotes` e ajuste o `RCLONE_DESTINO` |
| `invalid_grant` / `token expired` | App em "Teste" (7 dias) | Publique o app ou `rclone config reconnect gdrive:` |
| `Error 403: access_denied` | Conta não está em "Usuários de teste" | Adicione a conta (Parte 1, passo 5) |
| `rclone: command not found` só no cron | rclone fora do `PATH` do script | `which rclone`; o `backup.sh` já inclui `/usr/bin` e `/usr/local/bin` |
| A pasta aparece vazia no site | Outra conta logada no navegador | Confira a conta no canto superior direito do Drive |
| Não aparece a opção `drive.file` | Versão antiga do rclone | Digite `drive.file` no lugar do número |
