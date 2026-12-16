#!/usr/bin/env python3
"""Gera o site do GitHub Pages directamente a partir dos PDFs, para que o site seja igual aos PDFs.

    python build_pages.py --out docs --title "Titulo" --subtitle "..." \
        --slides documentos/Apresentacao.pdf --doc documentos/Relatorio.pdf \
        --download documentos/Apresentacao.pdf --download documentos/Relatorio.pdf

Cada pagina do PDF e convertida em imagem (pdftoppm), por isso o site mostra exactamente o PDF.
Escreve: <out>/index.html, <out>/apresentacao/ (visualizador de slides), <out>/documento/ (leitura continua)
e <out>/downloads/ (copia dos PDFs). Requer poppler-utils (pdftoppm, pdfinfo).
"""
from __future__ import annotations

import argparse
import html
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

CSS = """
*{box-sizing:border-box}html,body{margin:0;height:100%}
body{background:#12101a;color:#f3f1f7;font-family:system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif}
a{color:#c9a8ff}
.wrap{max-width:860px;margin:0 auto;padding:56px 24px}
h1{font-size:clamp(1.8rem,5vw,2.8rem);line-height:1.1;margin:0 0 12px}
p.sub{color:#a9a3b8;margin:0 0 36px;line-height:1.5}
.cards{display:grid;gap:14px}
.card{display:block;padding:20px 22px;border:1px solid #2a2538;border-radius:10px;background:#181523;text-decoration:none;color:inherit}
.card:hover,.card:focus-visible{border-color:#c9a8ff;outline:none}
.card b{display:block;font-size:1.1rem;margin-bottom:4px}.card span{color:#a9a3b8;font-size:.92rem}
h2{font-size:.8rem;letter-spacing:.12em;text-transform:uppercase;color:#a9a3b8;margin:36px 0 10px}
ul.dl{list-style:none;padding:0;margin:0}ul.dl li{padding:8px 0;border-top:1px solid #2a2538}
footer{margin-top:48px;color:#6f6a80;font-size:.8rem}
"""

SLIDES_TEMPLATE = """<!doctype html>
<html lang="pt"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<style>
*{{box-sizing:border-box}}html,body{{margin:0;width:100%;height:100%;overflow:hidden;background:#12101a;color:#fff;font-family:system-ui,Arial,sans-serif}}
#stage{{position:fixed;inset:0;display:grid;place-items:center}}
#slide{{display:block;max-width:100vw;max-height:calc(100vh - 56px);aspect-ratio:{ratio};object-fit:contain;background:#fff}}
#bar{{position:fixed;left:50%;bottom:10px;transform:translateX(-50%);display:flex;align-items:center;gap:10px;padding:6px 10px;background:rgba(0,0,0,.6);border-radius:999px}}
button,a.b{{border:0;border-radius:999px;padding:8px 14px;background:#fff;color:#211b2c;font-size:14px;cursor:pointer;text-decoration:none}}
button:focus-visible,a.b:focus-visible{{outline:3px solid #d5b9ff;outline-offset:2px}}
#pos{{min-width:56px;text-align:center;font-size:14px}}
@media(max-width:560px){{#bar{{gap:6px}}button,a.b{{padding:7px 10px}}}}
</style></head><body>
<main id="stage"><img id="slide" src="slide-01.png" alt="Slide 1 de {n}"></main>
<nav id="bar" aria-label="Controlos">
<a class="b" href="../" aria-label="Voltar">Início</a>
<button id="prev" type="button" aria-label="Slide anterior">Anterior</button>
<span id="pos" aria-live="polite">1 / {n}</span>
<button id="next" type="button" aria-label="Slide seguinte">Seguinte</button>
<button id="fs" type="button" aria-label="Ecrã inteiro">Ecrã inteiro</button>
<a class="b" href="{pdf}" aria-label="Descarregar PDF">PDF</a>
</nav>
<script>
const N={n};let i=0;const img=document.getElementById('slide'),pos=document.getElementById('pos');
function show(k){{i=Math.max(0,Math.min(N-1,k));img.src='slide-'+String(i+1).padStart(2,'0')+'.png';img.alt='Slide '+(i+1)+' de '+N;pos.textContent=(i+1)+' / '+N;history.replaceState(null,'','#'+(i+1));
 for(const d of[-1,1]){{const j=i+d;if(j>=0&&j<N)new Image().src='slide-'+String(j+1).padStart(2,'0')+'.png'}}}}
document.getElementById('prev').onclick=()=>show(i-1);document.getElementById('next').onclick=()=>show(i+1);
document.getElementById('fs').onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen();
addEventListener('keydown',e=>{{if(['ArrowRight','PageDown',' ','Enter'].includes(e.key)){{e.preventDefault();show(i+1)}}else if(['ArrowLeft','PageUp','Backspace'].includes(e.key)){{e.preventDefault();show(i-1)}}else if(e.key==='Home')show(0);else if(e.key==='End')show(N-1)}});
document.getElementById('stage').addEventListener('click',e=>show(i+(e.clientX>innerWidth*.35?1:-1)));
let sx=null;addEventListener('touchstart',e=>sx=e.changedTouches[0].clientX,{{passive:true}});
addEventListener('touchend',e=>{{if(sx===null)return;const d=e.changedTouches[0].clientX-sx;if(Math.abs(d)>40)show(i+(d<0?1:-1));sx=null}},{{passive:true}});
const h=Number(location.hash.slice(1));show(Number.isInteger(h)&&h>=1&&h<=N?h-1:0);
</script></body></html>
"""

DOC_TEMPLATE = """<!doctype html>
<html lang="pt"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#2b2833;color:#f3f1f7;font-family:system-ui,Arial,sans-serif}}
header{{position:sticky;top:0;z-index:2;display:flex;gap:12px;align-items:center;justify-content:space-between;padding:10px 16px;background:#12101a;border-bottom:1px solid #2a2538}}
header a{{color:#c9a8ff}}main{{max-width:900px;margin:0 auto;padding:18px 12px 60px}}
img{{display:block;width:100%;height:auto;margin:0 auto 14px;background:#fff;box-shadow:0 2px 12px rgba(0,0,0,.4)}}
</style></head><body>
<header><a href="../">← Início</a><span>{title} · {n} páginas</span><a href="{pdf}">PDF</a></header>
<main>
{imgs}
</main></body></html>
"""


def render(pdf: Path, dest: Path, prefix: str, dpi: int) -> tuple[int, str]:
    info = subprocess.run(["pdfinfo", str(pdf)], check=True, capture_output=True, text=True).stdout
    n = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))
    size = re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", info)
    ratio = f"{float(size.group(1)):.0f} / {float(size.group(2)):.0f}"
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-png", "-r", str(dpi), "-forcenum", str(pdf), f"{tmp}/p"], check=True)
        for k, f in enumerate(sorted(Path(tmp).glob("p-*.png")), 1):
            shutil.copy2(f, dest / f"{prefix}-{k:02}.png")
    return n, ratio


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--subtitle", default="")
    ap.add_argument("--slides")
    ap.add_argument("--slides-title", default="Apresentação")
    ap.add_argument("--doc")
    ap.add_argument("--doc-title", default="Documento")
    ap.add_argument("--download", action="append", default=[])
    ap.add_argument("--footer", default="")
    a = ap.parse_args()

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    down = out / "downloads"
    if down.exists():
        shutil.rmtree(down)
    down.mkdir()
    for f in a.download:
        shutil.copy2(f, down / Path(f).name)

    cards = []
    if a.slides:
        n, ratio = render(Path(a.slides), out / "apresentacao", "slide", 120)
        pdf = f"../downloads/{Path(a.slides).name}"
        (out / "apresentacao" / "index.html").write_text(
            SLIDES_TEMPLATE.format(title=html.escape(f"{a.title} · {a.slides_title}"), n=n, ratio=ratio, pdf=html.escape(pdf, quote=True)), encoding="utf-8")
        cards.append(f'<a class="card" href="apresentacao/"><b>{html.escape(a.slides_title)}</b><span>{n} slides, iguais ao PDF</span></a>')
    if a.doc:
        n, _ = render(Path(a.doc), out / "documento", "pagina", 100)
        pdf = f"../downloads/{Path(a.doc).name}"
        imgs = "\n".join(f'<img src="pagina-{k:02}.png" alt="Página {k} de {n}" loading="lazy">' for k in range(1, n + 1))
        (out / "documento" / "index.html").write_text(
            DOC_TEMPLATE.format(title=html.escape(f"{a.title} · {a.doc_title}"), n=n, pdf=html.escape(pdf, quote=True), imgs=imgs), encoding="utf-8")
        cards.append(f'<a class="card" href="documento/"><b>{html.escape(a.doc_title)}</b><span>{n} páginas, iguais ao PDF</span></a>')

    links = "\n".join(f'<li><a href="downloads/{html.escape(Path(f).name, quote=True)}">{html.escape(Path(f).name)}</a></li>' for f in a.download)
    (out / "index.html").write_text(
        f"""<!doctype html>
<html lang="pt"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(a.title)}</title><style>{CSS}</style></head><body><div class="wrap">
<h1>{html.escape(a.title)}</h1><p class="sub">{html.escape(a.subtitle)}</p>
<div class="cards">{''.join(cards)}</div>
<h2>Descarregar</h2><ul class="dl">{links}</ul>
<footer>{html.escape(a.footer)} Este site é gerado a partir dos PDFs: o que vês aqui é o que está nos PDFs.</footer>
</div></body></html>
""", encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
    print("OK", out)


if __name__ == "__main__":
    main()
