# -*- coding: utf-8 -*-
"""Imagen que sale al compartir la portada en LinkedIn, WhatsApp, etc. (1200x630, español e inglés).

Corre:  python tools/tarjeta_social.py   (usa Google Chrome sin ventana)
"""
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
TEXTOS = {
    "es": ("«el Doctor» Molina", "Apps completas, de la idea a <b>Google Play.</b>", "Desarrollador de apps y juegos · México", "me-graban-red-es"),
    "en": ("“the Doctor” Molina", "Complete apps, from idea to <b>Google Play.</b>", "App and game developer · Mexico", "me-graban-red-en"),
}
FUENTES = "https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@1,600&family=Space+Grotesk:wght@400;700&family=Syne:wght@800&display=swap"

for lang, (nombre, titulo, puesto, red) in TEXTOS.items():
    img = (RAIZ / "img").as_uri()
    fotos = "".join(f'<img src="{img}/proyectos/{f}.webp">' for f in ("arrancones-inicio", red, "diableros-carrera"))
    html = f"""<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="{FUENTES}"><style>
*{{box-sizing:border-box}}body{{margin:0;width:1200px;height:630px;overflow:hidden;background:#0E0B1F;color:#F7F1E6;font:26px "Space Grotesk";position:relative}}
.t{{position:absolute;left:64px;top:60px;width:570px}}.m{{font:italic 600 34px "Playfair Display";color:#F2C94C}}
h1{{font:800 56px/1.06 Syne;letter-spacing:-.02em;margin:58px 0 34px}}b{{color:#C6FF3D;font-weight:800}}p{{margin:0 0 4px}}.n{{font-weight:700;font-size:30px}}.p{{color:#B9B1CC}}
.f img{{position:absolute;width:236px;height:480px;object-fit:cover;object-position:top;border-radius:26px;border:6px solid #060411;outline:1px solid #ffffff3a;top:75px}}
.f img:nth-child(1){{left:640px}}.f img:nth-child(3){{left:938px}}.f img:nth-child(2){{left:772px;width:270px;height:550px;top:40px;z-index:2}}
</style><div class="t"><div class="m">Ganddda Studio</div><h1>{titulo}</h1><p class="n">{nombre}</p><p class="p">{puesto}</p></div><div class="f">{fotos}</div>"""
    with tempfile.TemporaryDirectory() as tmp:
        pag, png = Path(tmp) / "t.html", Path(tmp) / "t.png"
        pag.write_text(html, encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", f"--user-data-dir={tmp}\\perfil", "--hide-scrollbars", "--window-size=1200,630",
                        "--virtual-time-budget=6000", f"--screenshot={png}", pag.as_uri()], check=True, capture_output=True, timeout=50)
        Image.open(png).convert("RGB").crop((0, 0, 1200, 630)).save(RAIZ / "img" / f"portafolio-{lang}.jpg", quality=88)
    print("portafolio", lang)
