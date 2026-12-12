# playlist-downloader

Baixa todos os vídeos de uma playlist do YouTube como MP3.

## Instalação (uma vez)
1. Python 3.9+
2. ffmpeg (winget install ffmpeg | brew install ffmpeg | sudo apt install ffmpeg)
3. `pip install -r requirements.txt`

## Uso
    .venv/bin/python downloader.py "https://www.youtube.com/playlist?list="

    .venv/bin/python downloader.py "URL" -o minhas_musicas -q 320

Sem argumentos, o script pergunta a URL. Os MP3 vão para `downloads/<nome da playlist>/`.
Rodar de novo na mesma playlist baixa apenas o que ainda falta.

## Se parar de funcionar
O YouTube muda com frequência: `pip install -U yt-dlp`.

Use apenas para conteúdo seu, livre ou que você tem permissão de baixar.
