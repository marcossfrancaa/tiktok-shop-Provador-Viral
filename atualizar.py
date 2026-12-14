#!/usr/bin/env python3
"""Confere se esta skill é a versão mais nova do GitHub e, se não for, atualiza.
Rode no começo de TODA sessão, antes de qualquer vídeo: nunca trabalhe com versão velha.

Uso: python atualizar.py            confere e, se tiver versão nova, já atualiza
     python atualizar.py --confere  só confere e avisa, sem mudar nada

Como atualiza:
  - pasta clonada com git: git pull
  - pasta baixada em zip: baixa o zip novo por cima
Nunca apaga nem troca os seus arquivos: config.md, historico.md, .env e seus vídeos e fotos.
Se não conseguir atualizar, avisa e para: atualize à mão antes de seguir.
"""
import io
import os
import re
import shutil
import subprocess
import sys
import urllib.request
import zipfile

REPO = "marcossfrancaa/tiktok-shop-Provador-Viral"
RAMO = "main"
AQUI = os.path.dirname(os.path.abspath(__file__))
PROTEGE = ("config.md", "historico.md", ".env")
MIDIA = (".mp4", ".mov", ".png", ".jpg", ".jpeg", ".webp")
LINK = f"https://github.com/{REPO}"


def num(v):
    return tuple(int(x) for x in re.findall(r"\d+", v or "0"))


def local():
    p = os.path.join(AQUI, "VERSAO")
    return open(p, encoding="utf-8").read().strip() if os.path.exists(p) else "0"


def _baixa(url):
    req = urllib.request.Request(url, headers={"User-Agent": "skill-atualizar"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def eh_git():
    return os.path.isdir(os.path.join(AQUI, ".git")) and shutil.which("git")


def remoto(arq):
    """Conteúdo de um arquivo na versão do GitHub."""
    if eh_git():
        subprocess.run(["git", "-C", AQUI, "fetch", "--quiet", "origin", RAMO], capture_output=True)
        r = subprocess.run(["git", "-C", AQUI, "show", f"origin/{RAMO}:{arq}"],
                           capture_output=True, text=True)
        if r.returncode == 0:
            return r.stdout
    for url in (f"https://raw.githubusercontent.com/{REPO}/{RAMO}/{arq}",
                f"https://api.github.com/repos/{REPO}/contents/{arq}?ref={RAMO}"):
        try:
            req_url = url
            dados = _baixa(req_url)
            if "api.github.com" in url:
                import base64, json
                dados = base64.b64decode(json.loads(dados)["content"])
            return dados.decode("utf-8")
        except Exception:
            continue
    return None


def novidades(changelog, de):
    """Trechos do CHANGELOG mais novos que a versão `de`."""
    out, dentro = [], False
    for linha in (changelog or "").splitlines():
        m = re.match(r"##\s+(\S+)", linha)
        if m:
            dentro = num(m.group(1)) > num(de)
        if dentro:
            out.append(linha)
    return "\n".join(out).strip()


def protegido(rel):
    rel = rel.replace("\\", "/")
    return rel in PROTEGE or rel.lower().endswith(MIDIA)


def atualiza_zip():
    try:
        dados = _baixa(f"https://codeload.github.com/{REPO}/zip/refs/heads/{RAMO}")
    except Exception:
        dados = _baixa(f"https://api.github.com/repos/{REPO}/zipball/{RAMO}")
    z = zipfile.ZipFile(io.BytesIO(dados))
    n = 0
    for info in z.infolist():
        partes = info.filename.split("/", 1)
        if len(partes) < 2 or not partes[1] or info.is_dir():
            continue
        rel = partes[1]
        if rel.startswith("/") or ".." in rel.split("/"):
            continue
        destino = os.path.join(AQUI, rel)
        if protegido(rel) and os.path.exists(destino):
            continue
        os.makedirs(os.path.dirname(destino), exist_ok=True)
        with open(destino, "wb") as f:
            f.write(z.read(info))
        n += 1
    return n


def pare(motivo, v_local, v_remota):
    print(f"NÃO ATUALIZOU ({motivo}). Aqui está a {v_local} e a nova é a {v_remota}.\n"
          f"Não siga com a versão velha: baixe a nova em {LINK} (botão Code > Download ZIP), "
          "troque a pasta da skill guardando o seu config.md e o historico.md, e rode de novo.")
    return 3


def main():
    so_confere = "--confere" in sys.argv
    v_local = local()
    v_remota = (remoto("VERSAO") or "").strip()
    if not v_remota:
        print(f"Versão daqui: {v_local}. Não consegui olhar o GitHub (sem internet ou bloqueado).\n"
              f"Avise a pessoa e peça para conferir em {LINK} se a VERSAO de lá é a mesma antes de seguir.")
        return 4
    if num(v_remota) <= num(v_local):
        print(f"Skill atualizada (versão {v_local}). Pode seguir.")
        return 0
    print(f"TEM VERSÃO NOVA: {v_remota} (aqui está a {v_local}).")
    mud = novidades(remoto("CHANGELOG.md"), v_local)
    if mud:
        print("\nO que mudou:\n" + mud + "\n")
    if so_confere:
        print("Rode: python atualizar.py   (atualiza e depois LEIA o SKILL.md de novo)")
        return 2
    try:
        if eh_git():
            r = subprocess.run(["git", "-C", AQUI, "pull", "--ff-only", "origin", RAMO],
                               capture_output=True, text=True)
            if r.returncode != 0:
                return pare("git pull falhou: " + r.stderr.strip(), v_local, v_remota)
        else:
            n = atualiza_zip()
            print(f"{n} arquivos atualizados (config.md, historico.md, .env e mídia ficaram como estavam).")
    except Exception as e:
        return pare(str(e), v_local, v_remota)
    if num(local()) < num(v_remota):
        return pare("a VERSAO daqui não mudou", v_local, v_remota)
    print(f"Atualizada pra {local()}. LEIA o SKILL.md de novo antes de continuar: as regras podem ter mudado.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
