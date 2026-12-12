#!/usr/bin/env python3
"""Baixa todos os vídeos de uma playlist do YouTube como MP3.

Uso:
    python downloader.py                      (pergunta a URL)
    python downloader.py "URL_DA_PLAYLIST"
    python downloader.py "URL" -o minhas_musicas -q 320
"""
import argparse
import shutil
import sys
from pathlib import Path

try:
    from yt_dlp import YoutubeDL
except ImportError:
    sys.exit("yt-dlp não instalado. Rode: pip install -r requirements.txt")


def baixar(url: str, pasta: str = "downloads", qualidade: str = "192") -> None:
    if not shutil.which("ffmpeg"):
        sys.exit(
            "ffmpeg não encontrado (necessário para converter em MP3).\n"
            "  Windows: winget install ffmpeg\n"
            "  macOS:   brew install ffmpeg\n"
            "  Linux:   sudo apt install ffmpeg"
        )

    saida = Path(pasta)
    saida.mkdir(parents=True, exist_ok=True)

    opcoes = {
        "format": "bestaudio/best",
        # uma subpasta por playlist; "Avulsos" se for um vídeo único
        "outtmpl": str(saida / "%(playlist_title|Avulsos)s" / "%(title)s.%(ext)s"),
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": qualidade,
            },
            {"key": "FFmpegMetadata"},  # grava título/artista nas tags do MP3
        ],
        # lembra o que já baixou: rodar de novo só baixa o que falta
        "download_archive": str(saida / "baixados.txt"),
        "ignoreerrors": True,  # vídeo privado/removido não derruba a playlist
        "restrictfilenames": False,
        "windowsfilenames": True,
        "quiet": False,
    }

    with YoutubeDL(opcoes) as ydl:
        ydl.download([url])

    print(f"\nPronto! Arquivos em: {saida.resolve()}")


def main() -> None:
    p = argparse.ArgumentParser(description="Baixa playlist do YouTube em MP3")
    p.add_argument("url", nargs="?", help="URL da playlist")
    p.add_argument("-o", "--saida", default="downloads", help="pasta de saída")
    p.add_argument("-q", "--qualidade", default="192", help="kbps do MP3 (128/192/320)")
    args = p.parse_args()

    url = args.url or input("Cole a URL da playlist: ").strip()
    if not url:
        sys.exit("Nenhuma URL informada.")
    baixar(url, args.saida, args.qualidade)


if __name__ == "__main__":
    main()
