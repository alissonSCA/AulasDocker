import base64
import pathlib

from gen import Deck
import figTF as F

AQUI = pathlib.Path(__file__).parent


def tela(nome):
    """Captura de tela do sistema (JPEG embutido no slide)."""
    b64 = base64.b64encode((AQUI / f"shot_{nome}.jpg").read_bytes()).decode()
    return (f'<img src="data:image/jpeg;base64,{b64}" style="width:100%;display:block;border-radius:8px;'
            f'border:1px solid #d9e1ea;box-shadow:0 4px 14px rgba(18,48,75,.15)">')


PROJETOS = [
    ("anime_0", "Projeto 1 · porta 8001", "🍥 AnimeList", "Cada pessoa monta a própria lista de animes e dá nota de 1 a 10.",
     ["Lista: assistindo, completo, quero ver, dropado", "Notas, resenhas e **ranking da turma**",
      "20 animes já cadastrados", "**Upload:** capa do anime"]),
    ("poke_0", "Projeto 2 · porta 8002", "⚡ Pokédex & Times", "Pokédex com os 18 tipos, montagem de times e batalhas entre a turma.",
     ["45 pokémons e a tabela de vantagens de tipo", "Times de até 6 pokémons",
      "**Batalhas** duelo a duelo, decididas por atributos e tipo", "**Upload:** imagem do pokémon (vale desenho!)"]),
    ("fa_0", "Projeto 3 · porta 8003", "🎤 Fã-clube Musical", "Artistas do momento, discografia, shows e a música da semana.",
     ["18 artistas: K-pop, trap, funk, pop, sertanejo, forró", "Seguir artistas e ver álbuns",
      "**Votação** da música da semana", "**Upload:** foto do artista e capa do álbum"]),
    ("fig_1", "Projeto 4 · porta 8004", "📒 Álbum de Figurinhas", "Álbum virtual com pacotinhos diários e trocas entre colecionadores.",
     ["3 coleções: Animes, Futebol e Turma Docker", "3 pacotinhos por dia: comum, brilhante, lendária",
      "Repetidas e **mercado de trocas**", "**Upload:** imagem da figurinha"]),
    ("gacha_1", "Projeto 5 · porta 8005", "🔮 Gacha Quest", "RPG de coleção com personagens originais, invocações e a Torre.",
     ["24 heróis de 3★ a 5★", "Invocações 1x/10x com 5★ garantido na 90ª",
      "Equipe de 4 e **Torre dos desafios**", "**Upload:** o herói criado pela equipe"]),
]

FILE = "Slides_Trabalho_Final"


def build():
    d = Deck("Trabalho Final", "Docker & Linux — Trabalho Final")
    d.cover("Técnico em Informática · Docker & Linux", "Trabalho Final",
            "Implantar, agendar o backup e restaurar um sistema Django",
            ["$ crontab -l", "30 3 * * * /home/aluno/.../scripts/backup.sh >> .../logs/backup.log 2>&1",
             "$ tail -1 logs/backup.log",
             "✔ ==== Backup concluído: backups/backup_animelist_2026-12-10_0330.tar.gz ===="])

    # ---- O trabalho ----
    d.figure("A missão", "O trabalho inteiro em uma imagem", F.missao(),
             below=["Sistema no ar com Docker", "Backup automático de madrugada", "Cópia no Google Drive",
                    "Restore completo"])
    d.cards("Combinados", "Regras do jogo", [
        ("Equipes de 2 a 4", "O ideal é 3: ambiente, backup/cron e Drive/restore. Todos explicam tudo."),
        ("Prazo: 11/12/2026", "Entrega e apresentação até sexta-feira, 11 de dezembro."),
        ("Sem nada ao vivo", "A equipe registra prints ou um vídeo curto e apresenta as evidências.")],
        dark=True, hl=1)
    d.figure("Escolha o projeto", "Cinco sistemas prontos: a equipe escolhe um", F.projetos(),
             note="Todos: Django no `web`, PostgreSQL 16 no `db`, com upload de imagens. Pasta: `trabalho-final/projetos/`.")
    for shot, kicker, titulo, intro, itens in PROJETOS:
        d.figure(kicker, titulo, tela(shot), intro=intro, side=itens)
    d.figure("Arquitetura", "Todos seguem o mesmo desenho", F.arquitetura(),
             note="2 containers · 1 rede própria · 2 volumes · só a aplicação tem porta no computador")
    d.table("O que a equipe faz", "Quase tudo vem pronto. Faltam os TODO", ["Onde", "TODO (equipe)"], [
        ["`.env`", "Senhas, `SECRET_KEY` e o destino no Drive"],
        ["`docker-compose.yml`", "`restart: unless-stopped`"],
        ["`scripts/backup.sh`", "Enviar o backup ao Drive com `rclone`"],
        ["`crontab`", "A linha que roda o backup de madrugada"]], widths=[35, 65],
        note="Comece pelo README do projeto: cp .env.example .env → docker compose up -d --build")

    # ---- Crontab ----
    d.figure("Crontab", "O despertador do Linux", F.despertador())
    d.anatomy("Crontab", "Lendo uma linha", [
        ("30", "**minuto**"), ("3", "**hora**"), ("*", "**dia do mês**"), ("*", "**mês**"),
        ("*", "**dia da semana**"), ("/home/aluno/.../backup.sh", "**comando** (caminho absoluto)"),
        (">> .../backup.log", "guarda a saída no **log**"), ("2>&1", "e os **erros** também")],
        cols=4, note="Todo dia às 3h30. Edite com crontab -e e confira com crontab -l.")
    d.cards("Crontab", "Funciona na mão e não no cron?", [
        ("Caminho absoluto", "O cron não começa na pasta do projeto (use `pwd`)."),
        ("Log com 2>&1", "Sem log não há prova de que rodou."),
        ("Teste com */2", "A cada 2 minutos, confira o log e **volte para a madrugada**."),
        ("PC ligado", "Desligado na hora marcada? O backup não roda.")])

    # ---- Backup ----
    d.figure("Backup", "Do sistema, não só do banco", F.tres_partes())
    d.code("Backup", "Rodando o backup.sh", [
        "$ ./scripts/backup.sh",
        "[03:30:01] 1/5 Banco: exportando com pg_dump...",
        "[03:30:02] 2/5 Imagens: compactando o volume animelist_media...",
        "[03:30:02] 3/5 Projeto: código, compose, Dockerfile e .env...",
        "[03:30:02] 4/5 Empacotando e aplicando retenção (manter os 7 mais recentes)...",
        "[03:30:04] 5/5 Google Drive...   no Drive agora: 7 backup(s)",
        "✔ [03:30:04] ==== Backup concluído: backups/backup_animelist_2026-12-10_0330.tar.gz ===="], size=12)

    # ---- Drive ----
    d.figure("Google Drive", "Uma cópia fora do computador", F.drive_fluxo(),
             below=["Grátis e sem cartão", "Gmail **novo**, só da equipe", "Escopo `drive.file`: só os backups"])
    d.activity("Google Drive", "Configurar uma vez (~15 min)", "Passo a passo completo em `guia-google-drive.md`:", [
        "Criar um **Gmail novo** para a equipe", "Google Cloud: projeto + **Google Drive API**",
        "Cliente **App para computador**, escopo `drive.file`, **publicar o app**",
        "`rclone config` → remote `gdrive` e `chmod 600` no `rclone.conf`",
        "Completar o TODO do `backup.sh` e compartilhar a pasta com o professor"],
        [("Por que Gmail novo?", "A chave fica no PC do laboratório. Se vazar, não expõe a conta de ninguém."),
         ("Publicar o app", "Em \"Teste\" o acesso expira em 7 dias."),
         ("No fim", "`rclone config delete gdrive` e remover o app na conta Google.")])

    # ---- Restore e apresentação ----
    d.figure("Restore", "Destruir e trazer de volta", F.desastre(),
             note="docker compose down -v  →  ./scripts/restore.sh backups/<arquivo>.tar.gz  ·  registre com prints ou vídeo")
    d.table("Apresentação", "8 a 10 minutos, só com evidências", ["#", "Mostre", "Evidência"], [
        ["1", "Projeto e arquitetura", "Desenho dos containers, rede e volumes"],
        ["2", "Ambiente e sistema", "`docker compose ps` + prints com dados e imagens"],
        ["3", "Agendamento", "`crontab -l` + `logs/backup.log`"],
        ["4", "Backup no Drive", "Fim do `backup.sh` + pasta no Drive"],
        ["5", "Restore", "Antes → `down -v` → `restore.sh` → tudo de volta"]], widths=[6, 34, 60])
    d.table("Avaliação", "Rubrica", ["Critério", "Peso"], [
        ["Ambiente no ar (rede, banco sem porta, volumes, `restart`)", "2,0"], ["Sistema em uso, com imagens", "1,0"],
        ["Backup completo (banco + imagens + projeto)", "2,0"], ["Agendamento no cron, de madrugada, com log", "1,5"],
        ["Backup chegando no Google Drive", "1,5"], ["Restore completo (evidências)", "1,5"], ["Explicação e perguntas", "0,5"]],
        size=13.5, widths=[80, 20], note="Até 11/12 · detalhes em trabalho-final/rubrica.md")
    d.end("Dúvidas?", "Tudo está na pasta trabalho-final/ do repositório.",
          ["`README.md`: o enunciado", "`guia-crontab.md` · `guia-google-drive.md` · `guia-backup-restore.md`",
           "`rubrica.md` · `roteiro-apresentacao.md` · `modelo-entrega.md`"])
    return d
