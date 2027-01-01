"""Site ia-rse.fr (v2, démarche collective). `python3 build.py` pour l'aperçu (non indexé), `--prod` pour la mise en ligne."""
import html, json, pathlib, re, shutil, sys
ICI = pathlib.Path(__file__).resolve().parent; RACINE = ICI.parent; DEPOT = "https://github.com/Pando-Studio/ia-rse"; DIST = ICI / "dist"; PROD = "--prod" in sys.argv; URL = "https://ia-rse.fr"; MAIL = "contact@pando-studio.com"
def page(chemin, titre, desc, corps, indexer=True):
    robots = "" if PROD and indexer else '<meta name="robots" content="noindex">\n'
    h = f'''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{URL}{chemin}">
<meta property="og:title" content="{titre}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{URL}{chemin}"><meta property="og:locale" content="fr_FR">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/style.css"></head><body>
<a class="saut" href="#contenu">Aller au contenu</a>
<header><div class="w"><a class="nom" href="/">IA-RSE</a><nav aria-label="Navigation"><a href="/#demarche">La démarche</a><a href="/outils/">Outils</a><a href="/ressources/">Ressources</a><a href="/#rejoindre">Rejoindre</a></nav></div></header>
<main id="contenu">{corps}</main>
<footer><div class="w"><p>IA-RSE est une démarche ouverte, lancée par <a href="https://pando-studio.com/">Pando Studio</a>.</p><p><a href="{DEPOT}">Dépôt ouvert sur GitHub</a> · <a href="/mentions-legales/">Mentions légales</a></p></div></footer>
</body></html>
'''
    p = DIST / chemin.strip("/") / "index.html"; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(h)
if DIST.exists(): shutil.rmtree(DIST)
DIST.mkdir(); shutil.copy(ICI / "style.css", DIST)
(DIST / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#123c2e"/><path d="M9 9v14M14 23l4.500-14L23 23M15.700 18.500h5.600" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/></svg>')
(DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n" if PROD else "User-agent: *\nDisallow: /\n")
if PROD: (DIST / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{URL}/</loc></url><url><loc>{URL}/outils/</loc></url><url><loc>{URL}/ressources/</loc></url></urlset>\n')
page("/", "IA-RSE : écrire ensemble les règles de l'IA au travail", "Une démarche collective et ouverte sur l'IA et la RSE : des ressources choisies, une charte à écrire à plusieurs et les questions du terrain.", f'''
<div class="w hero"><h1>L'IA change le travail. Écrivons les règles ensemble.</h1>
<p>IA-RSE est une démarche collective et ouverte. Salariés, élus, tuteurs, responsables RSE, dirigeants : chacun voit une partie du sujet. Nous voulons les mettre autour de la même table.</p>
<a class="btn" href="#rejoindre">Rejoindre le premier groupe</a></div>
<section class="fond" id="demarche"><div class="w"><h2>Ce que nous construisons</h2><p class="texte">La démarche commence. Voici ce qui existe déjà et ce qui reste à faire.</p><div class="quatre">
<div><h3>Des ressources</h3><p>Chartes, guides, droit du travail, outils de mesure : une sélection courte, avec ce que chaque lien apporte.</p><p class="etat"><b>Ouvert.</b> <a href="/ressources/">Voir les ressources</a></p></div>
<div><h3>Des outils IA</h3><p>Des consignes à coller dans l'assistant que vous utilisez déjà, pour relire votre charte ou préparer une discussion.</p><p class="etat"><b>À l'essai.</b> <a href="/outils/">Voir les outils</a></p></div>
<div><h3>Une charte écrite à plusieurs</h3><p>Des règles courtes, discutées une par une, que chaque organisation adapte. Nous partons des bons modèles libres et nous écrivons ce qui manque.</p><p class="etat"><b>En cours.</b> <a href="{DEPOT}/blob/main/regles/r-0001-tache-de-debutant.md">Lire la première proposition</a></p></div>
<div><h3>Un dépôt ouvert</h3><p>Les règles, les outils et le code du site sont publics. Chacun peut proposer un changement et voir comment il est discuté.</p><p class="etat"><b>Ouvert.</b> <a href="{DEPOT}">Voir le dépôt</a></p></div>
<div><h3>Un rendez-vous</h3><p>Une heure en ligne par mois, autour d'un cas réel et d'une règle à améliorer. On repart avec quelque chose à essayer.</p><p class="etat"><b>À venir.</b> Date fixée avec les premiers inscrits.</p></div>
<div><h3>Les questions du terrain</h3><p>Un endroit pour dire ce qui bloque ou ce qui marche, et recevoir une réponse utile. Sans nommer son employeur.</p><p class="etat"><b>Plus tard,</b> quand des relecteurs indépendants pourront protéger chacun.</p></div></div></div></section>
<section><div class="w deux"><h2>La première question</h2><div><p class="question">Quand une tâche de débutant passe à l'IA, comment apprend-on encore le métier ?</p><p class="texte">L'IA et la RSE, c'est aussi savoir qui décide des usages, comment les salariés sont consultés, et quels usages valent l'énergie et le matériel demandés. Nous traiterons un sujet à la fois.</p></div></div></section>
<section class="fond" id="rejoindre"><div class="w deux"><h2>Rejoindre</h2><div class="texte"><p>Nous formons un premier groupe de huit à douze personnes, de métiers différents. Pas besoin d'être spécialiste de l'IA.</p>
<ul><li>Venir à un rendez-vous d'une heure.</li><li>Relire une règle et dire ce qui ne marcherait pas chez vous.</li><li>Proposer une ressource ou un exemple.</li><li>Essayer un outil et dire ce qu'il a raté.</li></ul>
<p><a class="btn" href="mailto:{MAIL}?subject=Rejoindre%20IA-RSE&body=Mon%20m%C3%A9tier%20%3A%0A%0ACe%20que%20j%27aimerais%20apporter%20ou%20trouver%20%3A%0A">Écrire pour rejoindre</a></p>
<p>Vous avez un compte GitHub ? Proposez directement dans <a href="{DEPOT}/blob/main/CONTRIBUTING.md">le dépôt</a>. Sinon, un e-mail suffit.</p>
<p>Ne racontez pas ici une situation personnelle au travail : ce message est lu par Pando Studio.</p></div></div></section>
<section id="qui"><div class="w deux"><h2>Qui est derrière ?</h2><div class="texte"><p>Pando Studio lance la démarche. C'est une société de conseil et de formation en IA, et elle compte s'en servir dans ses missions. Voici donc nos règles :</p>
<ul><li>Aucun texte issu d'une mission n'est publié sans l'accord écrit de l'entreprise.</li><li>Rejoindre la démarche n'entraîne aucune relance commerciale.</li><li>Les remontées des salariés ne passeront jamais par Pando Studio.</li><li>Les textes seront libres, et chacun pourra s'en servir sans nous.</li><li>Le nom et le site iront à une association si d'autres que nous s'engagent.</li></ul></div></div></section>''')
R = json.loads((RACINE / "ressources/ressources.json").read_text())
L = [(t["titre"], [(l["nom"], l["url"], l["apport"]) for l in t["liens"]]) for t in R["themes"]]
page("/ressources/", "Ressources IA et RSE : chartes, droit, dialogue, écologie", "Une sélection courte de ressources sur l'IA et la RSE : modèles de charte, dialogue social, droit du travail et empreinte écologique.", '<div class="w page"><h1>Ressources</h1><p class="texte">Une sélection courte, relue le 1er janvier 2027. Ces sites sont indépendants de nous. Il en manque un ? <a href="mailto:' + MAIL + '?subject=Ressource%20IA-RSE">Proposez-le</a>.</p>' + "".join(f"<h2>{t}</h2><ul class=liens>" + "".join(f'<li><a href="{u}">{n}</a><span>{d}</span></li>' for n, u, d in l) + "</ul>" for t, l in L) + "</div>")
def outil(nom):
    t = (RACINE / "outils" / f"{nom}.md").read_text()
    champ = lambda c: html.escape(re.search(rf"^{c}: (.+)$", t, re.M)[1], False)
    consigne = html.escape(re.search(r"```text\n(.*?)```", t, re.S)[1].strip())
    limite = html.escape(t.split("## Ce que l'outil ne fait pas")[1].strip(), False)
    return f'''<section class="outil"><h2>{champ("titre")}</h2><p class="texte">{champ("resume")}</p>
<pre id="{nom}" tabindex="0">{consigne}</pre><p><button class="btn" type="button" data-copie="{nom}">Copier la consigne</button></p>
<p class="texte"><b>Ses limites.</b> {limite}</p></section>'''
page("/outils/", "Outils IA : relire sa charte, préparer une discussion", "Des consignes libres à coller dans votre assistant IA pour relire une charte IA ou préparer une discussion au travail.", f'''<div class="w page"><h1>Outils</h1><div class="texte"><p>Copiez une consigne dans l'assistant IA que vous utilisez déjà. Rien à installer, et rien n'est envoyé à IA-RSE.</p>
<p><b>Avant de coller un texte,</b> retirez les noms de personnes, d'entreprise et de clients. Vérifiez aussi que votre employeur permet d'utiliser cet assistant.</p>
<p>L'IA peut se tromper. Ces outils préparent une discussion. Ils ne remplacent ni un juriste, ni la consultation du CSE, ni l'avis des personnes concernées.</p></div>
{outil("relire-ma-charte")}{outil("preparer-une-discussion")}
<p class="texte">Ces outils sont à l'essai. <a href="{DEPOT}/issues/new/choose">Dites-nous ce qui a raté</a>, ou <a href="mailto:{MAIL}?subject=Outil%20IA-RSE">écrivez-nous</a>, sans joindre votre charte.</p></div>
<script>document.querySelectorAll("[data-copie]").forEach(b=>b.onclick=async()=>{{const p=document.getElementById(b.dataset.copie),t=b.textContent;try{{await navigator.clipboard.writeText(p.textContent);b.textContent="Consigne copiée"}}catch(e){{getSelection().selectAllChildren(p);b.textContent="Texte sélectionné : copiez-le"}}setTimeout(()=>b.textContent=t,2500)}})</script>''')
page("/mentions-legales/", "Mentions légales : IA-RSE", "Éditeur, hébergeur et données personnelles du site ia-rse.fr.", f'''<div class="w page"><h1>Mentions légales</h1><div class="texte">
<h2>Éditeur</h2><p>Pando Studio, société par actions simplifiée au capital de 1 000 €, RCS de Nantes 853 321 040, TVA FR48853321040. Siège social : 40 rue La Tour d'Auvergne, 44200 Nantes. Contact : <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<h2>Directeur de la publication</h2><p>Yacine Arhaliass, président de Pando Studio.</p>
<h2>Hébergement</h2><p>OVH SAS, 2 rue Kellermann, 59100 Roubaix, France. Téléphone : 1007.</p>
<h2>Données personnelles</h2><p>Ce site n'a ni cookie, ni mesure d'audience, ni formulaire. Si vous nous écrivez, Pando Studio utilise votre adresse seulement pour vous répondre. Vous pouvez demander l'accès à vos données, leur correction ou leur suppression à la même adresse, et saisir la CNIL.</p><p>Les contributions faites sur GitHub sont publiques et suivent les règles de GitHub.</p></div></div>''', False)
print("construit", "prod" if PROD else "aperçu", DIST)
