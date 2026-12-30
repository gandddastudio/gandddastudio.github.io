"""Genera en/beta/index.html (Beta Zone) a partir de pruebas/index.html.

pruebas/index.html es la única fuente: diseño, lista de apps, `prod:true` y ligas.
Aquí solo viven los textos en inglés. Si cambia un texto en español que no esté
aquí, el guion se detiene y dice cuál falta, para que las dos páginas no se separen.
Lo llama tools/generar_sitio.py; también corre solo:  python tools/pruebas_en.py
"""
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
NUM = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight",
       "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen"]

# paquete: (nombre, frase)
APPS = {
    "diableros": ("Diableros de la Central", "Coming through! Haul the load across the market and collect all 21 cats."),
    "zzzas": ("Zzzap! Mosquito Smash", "That buzzing won't let you sleep! Move your phone, find it and… Zzzap!"),
    "esta_antojandome": ("¡Está antojándomeeeee!", "Build Mexican street food layer by layer before the craving wins."),
    "michis_amasadores": ("Kneady Cats!", "Knead with cat paws, sculpt shapes and collect 21 cats. Purr purr!"),
    "arrancones": ("Arrancones: La Herencia", "Inherit a car wash, build your ride and win drag races on legendary streets."),
    "universensualidad": ("Universensualidad", "Flirt, study and survive nine semesters of college. Adults 18+ only."),
    "mariposa_monarca": ("Monarch Butterfly", "Fly with Pápalo from Canada to Mexico: match flowers and free butterflies."),
    "micafedice": ("My Coffee Says", "Read the bottom of your coffee cup and get your daily horoscope."),
    "misuertehoy": ("My Luck Today", "Your lucky color, number and phrase, every day."),
    "tarotespanol": ("Spanish Tarot", "Readings with the 40-card Spanish deck and the tarot. Ask and reflect."),
    "weq": ("WeQ", "A pet on your screen that asks how you are and walks with you toward your goals."),
    "sillacaliente": ("Hot Seat: Interview Practice", "Rehearse your job interview with an interviewer who won't go easy on you."),
    "me_graban": ("Am I on Camera?", "Helps you look for hidden cameras in hotels, rentals and fitting rooms."),
    "letrero_neon": ("Neon LED Sign", "Turn your phone into a neon or LED sign with your own message."),
    "umbral": ("Umbral: Paranormal Monitor", "Watch the night with camera, EMF, knocks and sound. Everything gets logged."),
}
GRUPOS = {"Juegos": "Games", "Para ti": "For you", "Herramientas": "Tools"}

TEXTOS = [
    ('<html lang="es">', '<html lang="en">'),
    ("<title>Zona de Pruebas · Ganddda Studio</title>", "<title>Beta Zone · Ganddda Studio</title>"),
    ("Prueba las apps de Ganddda Studio antes que nadie: únete al grupo de testers y descárgalas desde Google Play.",
     "Try Ganddda Studio apps before anyone else: join the tester group and download them from Google Play."),
    ('<a class="volver" href="../en/beta/" hreflang="en" lang="en">English</a>',
     '<a class="volver" href="../../pruebas/" hreflang="es" lang="es">Español</a>'),
    ("Volver al sitio", "Back to the site"),
    ("Pruébalas antes que nadie", "Try them before anyone else"),
    ("Únete al grupo de testers</h2>", "Join the tester group</h2>"),
    ("Entra con la misma cuenta de Google que usas en Play Store y toca «Unirse al grupo». Es una sola vez y sirve para todas las apps.",
     "Sign in with the same Google account you use on the Play Store and tap “Join group”. You only do it once, and it works for every app."),
    ("Unirme al grupo", "Join the group"),
    ("Abre la liga de cada app", "Open each app's link"),
    ("Toca «Convertirme en verificador» y luego «Descargar en Google Play». Si te dice que no tienes acceso, espera unos minutos después del paso 1.",
     "Tap “Become a tester” and then “Download it on Google Play”. If it says you don't have access, wait a few minutes after step 1."),
    ("Ver las apps", "See the apps"),
    ("Las apps</h2>", "The apps</h2>"),
    ("«Unirme» te inscribe en la prueba; «Abrir en Play» funciona ya que estás inscrito.",
     "“Join the test” signs you up; “Open in Play” works once you're in."),
    ("Para compartir por WhatsApp", "Share it with a friend"),
    ("Un mensaje listo con todas las ligas. Cópialo y mándalo a quien quieras invitar.",
     "A ready-made message with every link. Copy it and send it to anyone you'd like to invite."),
    ("Copiar mensaje", "Copy message"),
    ("Déjalas instaladas 14 días</b>", "Keep them installed for 14 days</b>"),
    ("Google pide que los testers usen la app dos semanas antes de publicarla. Ábrela de vez en cuando, aunque sea un ratito.",
     "Google asks testers to use an app for two weeks before it can launch. Open it now and then, even for a minute."),
    ("Cuéntanos todo", "Tell us everything"),
    ('Desde la ficha de Play puedes dejar comentarios privados, o escríbenos a',
     "You can leave private feedback on the app's Play page, or write to us at"),
    ("Es gratis</b>", "It's free</b>"),
    ("Las compras dentro de las apps son reales; no tienes que comprar nada para probar.",
     "In-app purchases are real; you don't have to buy anything to test."),
    ('<a href="../soporte.html">Soporte</a>', '<a href="../support.html">Support</a>'),
    ("Muy pronto: todavía está en prueba interna. Te avisamos cuando abra.",
     "Coming soon: still in internal testing. We'll let you know when it opens."),
    ("Unirme a la prueba", "Join the test"),
    ("Abrir en Play</a>", "Open in Play</a>"),
    ("Recién llegada: si Play dice que aún no está disponible, vuelve a intentarlo en uno o dos días.",
     "Just arrived: if Play says it isn't available yet, try again in a day or two."),
    ("Descargar en Google Play</a>", "Get it on Google Play</a>"),
    ("Ya está en la tienda para todos: descárgala y déjanos tu reseña.",
     "It's in the store for everyone: download it and leave us a review."),
    ("Ya en la tienda · Gracias, testers", "Now in the store · Thank you, testers"),
    ("Estas ya pasaron la prueba y se descargan directo desde Google Play.",
     "These passed testing and download straight from Google Play."),
    ("¡Hola! Te invito a probar las apps de Ganddda Studio antes de que salgan a la tienda 🙌",
     "Hi! I'd like to invite you to try Ganddda Studio apps before they launch 🙌"),
    ("1) Únete al grupo de testers (con la cuenta de Google de tu Play Store):",
     "1) Join the tester group (with your Play Store Google account):"),
    ("2) Entra a la liga de cada app, toca «Convertirme en verificador» y descárgala:",
     "2) Open each app's link, tap “Become a tester” and download it:"),
    ("Déjalas instaladas 14 días y ábrelas de vez en cuando. ¡Gracias por la ayuda!",
     "Keep them installed for 14 days and open them now and then. Thanks for the help!"),
    ("Copiado. Ya puedes pegarlo en WhatsApp.", "Copied. Now you can paste it in any chat."),
    ("Quedó seleccionado: cópialo con Ctrl+C o mantén presionado.", "It's selected: copy it with Ctrl+C or press and hold."),
    # Rutas: en/beta/ queda un nivel más abajo que pruebas/. "../" ya es en/.
    ('href="../img/', 'href="../../img/'),
    ('src="img/', 'src="../../pruebas/img/'),
]


def generar_beta():
    html = (RAIZ / "pruebas" / "index.html").read_text(encoding="utf-8")
    filas = re.findall(r"^ \{g:'.*$", html, re.M)
    prod = sum("prod:true" in f for f in filas)
    prueba = len(filas) - prod

    def fila(m):
        p = m["p"]
        if p not in APPS:
            raise SystemExit(f"Falta la app «{p}» en inglés (tools/pruebas_en.py)")
        n, d = (t.replace("'", "’") for t in APPS[p])
        return f" {{g:'{GRUPOS[m['g']]}',n:'{n}',i:'{m['i']}',p:'com.ganddda.{p}',d:'{d}'{m['r']}"
    html, k = re.subn(r"^ \{g:'(?P<g>[^']*)',n:'[^']*',i:'(?P<i>[^']*)',p:'com\.ganddda\.(?P<p>[^']*)',d:'[^']*'(?P<r>.*)$",
                      fila, html, flags=re.M)
    if k != len(filas):
        raise SystemExit("Una fila de apps no tiene el formato esperado en pruebas/index.html")

    lead = (f"{NUM[prueba].capitalize()} apps made in Mexico are in testing on Google Play, and {NUM[prod]} are already in "
            "the store. Join with your Google account, install them for free and tell us what you think. "
            "Your feedback decides what launches.")
    html, k = re.subn(r'<p class="lead">.*?</p>', f'<p class="lead">{lead}</p>', html)
    faltan = [] if k == 1 else ["lead"]
    for es, en in TEXTOS:
        if es not in html:
            faltan.append(es)
        # Apóstrofo curvo: el recto cortaría los textos que van dentro del código.
        html = html.replace(es, en.replace("'", "’"))
    if faltan:
        raise SystemExit("Textos que ya no están en pruebas/index.html:\n- " + "\n- ".join(faltan))
    destino = RAIZ / "en" / "beta" / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(html, encoding="utf-8", newline="\n")
    return prueba, prod


if __name__ == "__main__":
    print("Beta Zone: %d en prueba, %d en la tienda" % generar_beta())
