# Youtube Playlist Downloader

Muita gente me pedia para baixar músicas do YouTube, então criei este script para automatizar isso: você cola a URL de uma playlist e ele baixa todos os vídeos como MP3.

## O que faz
- Baixa uma playlist inteira do YouTube em MP3
- Organiza em `downloads/<nome da playlist>/`
- Grava título e artista nas tags do MP3
- Lembra o que já baixou: rodar de novo baixa só o que falta
- Pula vídeos privados ou removidos sem parar o resto
- Qualidade ajustável (128, 192 ou 320 kbps)

## Tecnologias
Python, [yt-dlp](https://github.com/yt-dlp/yt-dlp) e ffmpeg.

## Instalação (uma vez)

Requisitos: Python 3.9+ e ffmpeg.

### macOS / Linux
```bash
brew install ffmpeg            # Linux: sudo apt install ffmpeg
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Windows
```powershell
winget install ffmpeg
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

No macOS o comando `python` e o `pip` globais podem não existir. Use `python3` e `python -m pip`, sempre dentro do `.venv`.

## Uso
```bash
.venv/bin/python downloader.py "https://www.youtube.com/playlist?list=ID_DA_PLAYLIST"
.venv/bin/python downloader.py "URL" -o minhas_musicas -q 320
```

Sem argumentos, o script pergunta a URL. Use a URL entre aspas, sem barras antes de `?` e `=`.
Os MP3 vão para `downloads/<nome da playlist>/`. Rodar de novo na mesma playlist baixa apenas o que ainda falta.

## Se parar de funcionar
O YouTube muda com frequência: `python -m pip install -U yt-dlp`.

Os avisos sobre "JavaScript runtime" não impedem o download. Para removê-los, instale o Deno (`brew install deno`).

## Aviso
Use apenas para conteúdo seu, livre ou que você tem permissão de baixar. Baixar vídeos do YouTube pode violar os termos do serviço.
