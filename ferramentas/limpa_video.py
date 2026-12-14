#!/usr/bin/env python3
"""Tira os metadados de um vídeo (data, aparelho, programa, assinatura do encoder)
sem perder qualidade. Uso: python ferramentas/limpa_video.py video.mp4 [saida.mp4]
Precisa do ffmpeg instalado."""
import json, shutil, subprocess, sys
from pathlib import Path

def limpa(entrada: Path, saida: Path) -> None:
    sonda = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=codec_name", "-of", "json", str(entrada)],
        capture_output=True, text=True, check=True)
    codec = (json.loads(sonda.stdout).get("streams") or [{}])[0].get("codec_name", "")
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(entrada),
           "-map", "0:v?", "-map", "0:a?", "-c", "copy",
           "-map_metadata", "-1", "-map_chapters", "-1",
           "-metadata:s", "handler_name=", "-fflags", "+bitexact",
           "-flags:v", "+bitexact", "-flags:a", "+bitexact"]
    if codec == "h264":
        cmd += ["-bsf:v", "filter_units=remove_types=6"]  # tira a assinatura do encoder
    if saida.suffix.lower() in (".mp4", ".mov", ".m4v"):
        cmd += ["-movflags", "+faststart"]
    subprocess.run(cmd + [str(saida)], check=True)

def confere(arquivo: Path) -> list[str]:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format_tags:stream_tags", "-of", "json", str(arquivo)],
                       capture_output=True, text=True, check=True)
    dados = json.loads(r.stdout)
    sobra = []
    permitidas = {"major_brand", "minor_version", "compatible_brands",
                  "language", "handler_name", "vendor_id"}
    for chave, valor in (dados.get("format", {}).get("tags") or {}).items():
        if chave not in permitidas:
            sobra.append(f"{chave}={valor}")
    for s in dados.get("streams", []):
        for chave, valor in (s.get("tags") or {}).items():
            if chave not in permitidas:
                sobra.append(f"{chave}={valor}")
    return sobra

def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    if not shutil.which("ffmpeg"):
        print("Instale o ffmpeg primeiro.")
        return 1
    entrada = Path(sys.argv[1])
    saida = Path(sys.argv[2]) if len(sys.argv) > 2 else entrada.with_name(entrada.stem + "_limpo" + entrada.suffix)
    limpa(entrada, saida)
    sobra = confere(saida)
    if sobra:
        print("ATENÇÃO, ainda sobrou:", ", ".join(sobra))
        return 2
    print(f"Limpo: {saida}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
