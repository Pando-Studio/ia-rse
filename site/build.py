"""Site ia-rse.fr, fabriqué à partir des règles, des outils et des ressources du dépôt.
`python3 site/build.py` pour l'aperçu (non indexé), `--prod` pour la mise en ligne."""
import html, json, pathlib, re, shutil, sys
ICI = pathlib.Path(__file__).resolve().parent; RACINE = ICI.parent; DEPOT = "https://github.com/Pando-Studio/ia-rse"; DIST = ICI / "dist"; PROD = "--prod" in sys.argv; URL = "https://ia-rse.fr"; MAIL = "contact@pando-studio.com"
NOM = "Initiative IA et RSE"; SIGNATURE = "Une démarche collective et ouverte pour décider ensemble de l'IA au travail"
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
<p class="bandeau"><b>Projet en cours de création, brouillon.</b> Les textes vont encore changer. <a href="mailto:{MAIL}?subject=Avis%20sur%20ia-rse.fr">Donner un avis</a></p>
<header><div class="w"><a class="nom" href="/">{NOM}</a><nav aria-label="Navigation"><a href="/charte/">La charte</a><a href="/outils/">Outils</a><a href="/ressources/">Comprendre</a><a href="/#rejoindre">Rejoindre</a></nav></div></header>
<main id="contenu">{corps}</main>
<footer><div class="w"><p><b>{NOM}.</b> {SIGNATURE}, lancée par <a href="https://pando-studio.com/">Pando Studio</a>.</p><p><a href="{DEPOT}">Textes et code publics</a> · <a href="/mentions-legales/">Mentions légales</a></p></div></footer>
</body></html>
'''
    p = DIST / chemin.strip("/") / "index.html"; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(h)
if DIST.exists(): shutil.rmtree(DIST)
DIST.mkdir(); shutil.copy(ICI / "style.css", DIST); shutil.copy(ICI / "composer.js", DIST)
(DIST / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#123c2e"/><path d="M9 9v14M14 23l4.500-14L23 23M15.700 18.500h5.600" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/></svg>')
(DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n" if PROD else "User-agent: *\nDisallow: /\n")
if PROD: (DIST / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{URL}/</loc></url><url><loc>{URL}/charte/</loc></url><url><loc>{URL}/outils/</loc></url><url><loc>{URL}/atelier/</loc></url><url><loc>{URL}/ressources/</loc></url><url><loc>{URL}/ressources/impact-social/</loc></url><url><loc>{URL}/ressources/impact-environnemental/</loc></url><url><loc>{URL}/ressources/ia-et-emploi/</loc></url></urlset>\n')
# --- Lecture des textes du dépôt
def ligne(t):  # gras et liens, rien de plus
    t = html.escape(t, False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', t)
def texte(t):
    return "".join("<ul>" + "".join(f"<li>{ligne(l[2:])}</li>" for l in b.splitlines()) + "</ul>" if b.startswith("- ") else f"<p>{ligne(b)}</p>" for b in t.strip().split("\n\n"))
def lire(f):
    t = f.read_text(); tete, reste = t.split("---\n", 2)[1:]
    d = dict(l.split(": ", 1) for l in tete.splitlines()); d["question"] = re.search(r"^# (.+)$", reste, re.M)[1]; d["fichier"] = f.name
    for titre, bloc in re.findall(r"^## (.+?)\n\n(.*?)(?=\n## |\Z)", reste, re.S | re.M): d[titre] = bloc.strip()
    return d
REGLES = [lire(f) for f in sorted((RACINE / "regles").glob("r-*.md"))]
for n, r in enumerate(REGLES, 1): r["n"] = n; r["regle"] = r["La règle"].removeprefix("> ")
SUJETS = list(dict.fromkeys(r["sujet"] for r in REGLES))
CHARTE = "\n\n".join(f"{r['n']}. {r['titre']}\n{r['regle']}" for r in REGLES)
COPIE = '<script>document.querySelectorAll("[data-copie]").forEach(b=>b.onclick=async()=>{const p=document.getElementById(b.dataset.copie),t=b.textContent;try{await navigator.clipboard.writeText(p.textContent);b.textContent="Copié"}catch(e){getSelection().selectAllChildren(p);b.textContent="Texte sélectionné : copiez-le"}setTimeout(()=>b.textContent=t,2500)})</script>'

# --- Accueil : reconnaître, expliquer, montrer le choix, dire la vision, répondre, rassurer (voir LANGAGE.md)
SOUCI = {"Apprendre le métier": "Y aura-t-il une place pour les débutants ?", "Décider ensemble": "Qui décide, et qui vérifie ?", "Limiter l'empreinte": "Est-ce que cela vaut l'énergie dépensée ?", "Tenir la charte": "Et dans un an ?"}
sommaire = "".join(f'<div><p class="souci">{SOUCI[s]}</p><h3>{s}</h3><ol start="{[r["n"] for r in REGLES if r["sujet"] == s][0]}">' + "".join(f'<li><a href="/charte/#{r["id"]}">{r["titre"]}</a></li>' for r in REGLES if r["sujet"] == s) + "</ol></div>" for s in SUJETS)
page("/", f"{NOM} : décider ensemble de l'IA au travail", "Bien maîtrisée, l'IA nous fait progresser. Mal maîtrisée, elle peut nuire. Une charte libre pour en décider ensemble, au travail.", f"""
<div class="w hero"><p class="signature">{SIGNATURE}.</p><h1><span>Bien maîtrisée, l'IA nous fait progresser.</span> <span>Mal maîtrisée, elle peut nuire.</span> <span>Écrivons les règles ensemble.</span></h1>
<p>Pour l'emploi des jeunes, les savoir-faire et l'environnement, beaucoup dépend de nos choix. L'Initiative IA et RSE aide les équipes à décider ce qu'elles confient à l'IA, et ce qu'elles gardent.</p>
<p class="actions"><a class="btn" href="/charte/">Lire la charte</a> <a class="btn clair" href="/outils/#composer">Préparer la nôtre</a></p>
<p class="garanties">Gratuit, sans compte, sans relance commerciale.</p></div>
<section class="fond" id="pourquoi"><div class="w"><h2>Curieux et inquiet à la fois ? C'est normal.</h2><p class="texte">Au travail comme chez les jeunes, l'espoir et la crainte sont tous les deux très partagés. Ils méritent mieux qu'un débat pour ou contre.</p>
<div class="faces"><div><h3>Les salariés de bureau, face à l'IA dans leur métier</h3><p><b>42 %</b> ressentent de la curiosité</p><p><b>35 %</b> ressentent de l'inquiétude</p></div>
<div><h3>Les jeunes de 18 à 24 ans</h3><p><b>62 %</b> pensent qu'elle leur fera gagner du temps</p><p><b>45 %</b> ont peur qu'elle remplace leur travail, actuel ou futur</p></div></div>
<p class="note">Salariés : <a href="https://www.cegid.com/fr/wp-content/uploads/sites/7/2026/09/opinionway-cegid-enquete-juin-2026-fr.pdf">sondage OpinionWay pour Cegid</a>, 500 personnes en France, juin 2026. Jeunes : <a href="https://www.ipsos.com/sites/default/files/ct/news/documents/2026-11/ipsos-bva-fjj-macif-barometre-jeunes-entreprise-2026-rapport%20complet.pdf">enquête Ipsos bva pour la Fondation Jean-Jaurès et la Macif</a>, 1 000 personnes, octobre 2026.</p></div></section>
<section id="enjeux"><div class="w"><h2>Trois sujets où nos choix comptent</h2><div class="trois enjeux">
<div><h3>La place des débutants</h3><p>Les embauches de jeunes en CDI ont davantage baissé dans les métiers les plus exposés à l'IA : 28 %, contre 8 % dans les moins exposés. La part de l'IA n'est pas établie.</p><p class="geste"><b>Ce qu'une équipe peut faire :</b> prévoir comment le métier s'apprendra quand une tâche change.</p><p class="etat"><a href="/ressources/impact-social/">Lire la page sur l'impact social</a></p></div>
<div><h3>Les savoir-faire</h3><p>L'IA peut aider à apprendre, ou faire à notre place. Sur 18 essais menés avec des adultes, huit montrent un gain une fois l'IA retirée, cinq une perte et cinq aucun écart net.</p><p class="geste"><b>Ce qu'une équipe peut faire :</b> choisir quand on travaille sans l'IA, et quand on s'en sert.</p><p class="etat"><a href="https://pando-studio.com/blog/ia-formation-adultes/">Lire l'article sur la formation</a></p></div>
<div><h3>L'environnement</h3><p>Une question écrite pèse peu, c'est le volume qui compte. Les centres de données du monde, tous usages confondus, ont consommé 17 % d'électricité de plus en 2025.</p><p class="geste"><b>Ce qu'une équipe peut faire :</b> garder les usages utiles, et faire durer son matériel.</p><p class="etat"><a href="/ressources/impact-environnemental/">Lire la page sur l'impact environnemental</a></p></div></div></div></section>
<section class="fond" id="histoire"><div class="w"><h2>Ce que change une discussion</h2><p class="texte">Léa commence dans un cabinet comptable. L'IA saisit désormais les factures, une tâche confiée avant aux débutants.</p><div class="recits">
<div><h3>Si on n'en parle pas</h3><p>On demande à Léa de contrôler. Elle ne sait pas bien quoi chercher, et son tuteur manque de temps.</p><p>Deux ans plus tard, elle doute encore de ses contrôles.</p></div>
<div class="oui"><h3>Si l'équipe en décide</h3><p>Ils écrivent ce que cette tâche apprenait. Chaque semaine, Léa traite quelques factures seule, puis cherche avec son tuteur les erreurs glissées dans d'autres.</p><p>Deux ans plus tard, elle sait quand l'IA se trompe. Elle l'explique à la personne qui arrive.</p></div></div>
<p class="texte">Dans cette histoire, l'équipe s'est servie de trois règles : <a href="/charte/#r-0001">remplacer ce que la tâche apprenait</a>, <a href="/charte/#r-0002">protéger le temps du tuteur</a> et <a href="/charte/#r-0003">apprendre sans l'IA, puis avec</a>.</p>
<p class="note">Une histoire imaginée, pour montrer le choix. Une règle ne garantit pas la deuxième fin : elle aide à se poser la question à temps.</p></div></section>
<section class="vision"><div class="w"><p>Nous voulons un travail où l'IA aide chacun à progresser, où les débutants ont leur place, et où l'on choisit ce qui vaut l'énergie dépensée.</p><p class="suite-vision">C'est le sens de RSE : la responsabilité sociale et environnementale. Autrement dit, l'effet de nos choix sur les personnes et sur la planète.</p></div></section>
<section id="charte"><div class="w"><h2>Une charte libre, à adapter chez vous</h2><p class="texte">Dix règles courtes, à garder, changer ou refuser. Trois suffisent pour commencer. Chacune dit comment la vérifier, et ce qu'elle ne règle pas.</p><div class="quatre sommaire">{sommaire}</div>
<p class="etat"><b>Version de travail.</b> Des personnes extérieures doivent encore relire ces règles : c'est le rôle du premier groupe.</p></div></section>
<section class="fond" id="etapes"><div class="w"><h2>Comment s'en servir</h2><div class="quatre">
<div><h3>1. Adapter</h3><p>Vous choisissez quelques règles et remplissez les blancs. Trois règles suffisent pour commencer, sans compte et sans IA.</p><p class="etat"><a href="/outils/#composer">Préparer une première version</a></p></div>
<div><h3>2. Discuter</h3><p>Vous réunissez des métiers différents, débutants compris. Chacun dit ce qu'il garde, change ou refuse.</p><p class="etat"><a href="/outils/#preparer-une-discussion">Préparer une discussion</a> · <a href="/atelier/">Déroulé de la réunion</a></p></div>
<div><h3>3. Tenir</h3><p>Une fois par an, vous regardez ce qui est appliqué et ce qui doit changer.</p><p class="etat"><a href="/outils/#relire-ma-charte">Relire ma charte</a></p></div>
<div><h3>4. Partager</h3><p>Ce que vous avez appris peut améliorer la charte commune, sans nommer votre entreprise.</p><p class="etat"><a href="{DEPOT}/blob/main/CONTRIBUTING.md">Proposer un changement</a></p></div></div></div></section>
<section id="publics"><div class="w"><h2>Chacun y a sa place</h2><dl class="publics">
<div><dt>Vous débutez</dt><dd>Votre apprentissage est la première règle de la charte. Votre avis compte dans la discussion.</dd></div>
<div><dt>Vous transmettez un métier</dt><dd>Votre savoir-faire est au centre, et la charte prévoit du temps pour le transmettre.</dd></div>
<div><dt>Vous représentez le personnel</dt><dd>Un support pour préparer l'échange. Une charte ne remplace ni la consultation du CSE, ni un accord négocié.</dd></div>
<div><dt>Vous dirigez une équipe</dt><dd>Un point de départ simple, avec ses limites écrites. Pour le droit, voyez un juriste.</dd></div>
<div><dt>Vous suivez la RSE</dt><dd>Une façon de vérifier pour chaque règle, et pas de label à afficher.</dd></div></dl></div></section>
<section class="fond" id="rejoindre"><div class="w deux"><h2>Rejoindre le premier groupe</h2><div class="texte"><p>Nous cherchons huit à douze personnes de métiers différents. Pas besoin d'être spécialiste de l'IA, ni d'y être favorable.</p>
<p>Une heure en ligne par mois, autour d'une règle. Chacun dit ce qui irait ou non chez lui, et le texte change. La date sera fixée avec les premiers inscrits.</p>
<p><a class="btn" href="mailto:{MAIL}?subject=Rejoindre%20l%27Initiative%20IA%20et%20RSE&body=Mon%20m%C3%A9tier%20%3A%0A%0ALa%20r%C3%A8gle%20qui%20m%27int%C3%A9resse%20%3A%0A">Écrire pour rejoindre</a></p>
<p class="note">Pour protéger chacun, ne racontez pas ici une situation personnelle au travail : ce message est lu par Pando Studio. Un espace pour ces questions viendra plus tard, avec des relecteurs indépendants.</p></div></div></section>
<section id="qui"><div class="w deux"><h2>Qui est derrière, et avec quelles garanties ?</h2><div class="texte"><p>Pando Studio lance la démarche. Cette société vit du conseil et de la formation en IA, et elle compte utiliser la charte dans ses missions. L'initiative reste gratuite, et voici ce que nous nous engageons à respecter :</p>
<ul><li>Rejoindre la démarche n'entraîne aucune relance commerciale.</li><li>Les remontées des salariés ne passeront jamais par Pando Studio.</li><li>Aucun texte issu d'une mission n'est publié sans l'accord écrit de l'entreprise.</li><li>Les textes sont libres et publics, et chacun peut s'en servir sans nous.</li><li>Le nom et le site iront à une association si d'autres que nous s'engagent.</li></ul></div></div></section>""")

# --- La charte
def regle(r):
    return f"""<article class="regle" id="{r['id']}"><p class="num">Règle {r['n']}</p><h3>{r['titre']}</h3><p class="demande">{r['question']}</p>
<blockquote id="t-{r['id']}">{html.escape(r['regle'], False)}</blockquote><p><button class="copier" type="button" data-copie="t-{r['id']}" aria-label="Copier la règle {r['n']}">Copier la règle</button></p>
<details><summary>Pourquoi, comment vérifier, ses limites</summary><h4>Pourquoi</h4>{texte(r['Pourquoi'])}<h4>Comment vérifier</h4>{texte(r['Comment vérifier'])}<h4>Ce que la règle ne fait pas</h4>{texte(r['Ce que la règle ne fait pas'])}<h4>Pour aller plus loin</h4>{texte(r['Pour aller plus loin'])}<p><a href="{DEPOT}/blob/main/regles/{r['fichier']}">Proposer un changement</a></p></details></article>"""
page("/charte/", "Charte IA et RSE : dix règles à adapter", "Dix règles libres pour une charte IA : tâches des débutants, temps du tuteur, avis des salariés, données, relecture humaine, empreinte écologique.", f"""<div class="w page"><h1>La charte</h1><div class="texte"><p>Dix règles à copier, à changer ou à refuser. Les [crochets] indiquent ce que votre équipe doit décider. Une petite équipe peut commencer par trois règles.</p>
<p><b>Version de travail 0.1.</b> Des personnes extérieures doivent encore la relire. <a href="#adopter">À savoir avant de l'adopter</a>.</p>
<p class="actions"><a class="btn" href="/outils/#composer">Préparer la nôtre</a> <button class="btn clair" type="button" data-copie="charte-entiere">Copier les dix règles</button></p></div><pre id="charte-entiere" hidden>{html.escape(CHARTE)}</pre>
{"".join(f"<h2 class='sujet'>{s}</h2>" + "".join(regle(r) for r in REGLES if r["sujet"] == s) for s in SUJETS)}
<h2 class="sujet" id="adopter">Avant de l'adopter</h2><div class="texte suite"><p>Une charte sert à se mettre d'accord. Elle ne remplace ni la consultation du CSE, ni un accord négocié.</p><p>Selon son contenu, elle peut devoir suivre les règles du règlement intérieur, surtout si elle prévoit des sanctions. Ce texte n'est pas un conseil juridique : voyez un juriste avant de la rendre obligatoire.</p></div>
<p class="texte suite">Une règle manque, ou ne marcherait pas chez vous ? <a href="{DEPOT}/issues/new/choose">Dites-le ici</a> ou <a href="mailto:{MAIL}?subject=Une%20r%C3%A8gle%20pour%20la%20charte">par e-mail</a>.</p></div>
<script>function ouvrir(){{const r=document.getElementById(location.hash.slice(1));if(r&&r.matches(".regle"))r.querySelector("details").open=true}}ouvrir();addEventListener("hashchange",ouvrir)</script>{COPIE}""")

# --- Les outils
def outil(nom, etape):
    t = (RACINE / "outils" / f"{nom}.md").read_text()
    champ = lambda c: html.escape(re.search(rf"^{c}: (.+)$", t, re.M)[1], False)
    consigne = html.escape(re.search(r"```text\n(.*?)```", t, re.S)[1].strip().replace("[collez ici les règles de ia-rse.fr/charte]", CHARTE))
    return f"""<section class="outil" id="{nom}"><p class="num">{etape}</p><h2>{champ("titre")}</h2><p class="texte">{champ("resume")}</p>
<pre id="c-{nom}" tabindex="0" aria-label="Consigne : {champ("titre")}">{consigne}</pre><p><button class="btn" type="button" data-copie="c-{nom}">Copier la consigne</button></p>
<p class="texte"><b>Ses limites.</b> {html.escape(t.split("## Ce que l'outil ne fait pas")[1].strip(), False)}</p></section>"""
DEPART = {"r-0001", "r-0004", "r-0008"}  # une règle par sujet, cochées au départ
def blancs(r):  # les [crochets] deviennent des champs ; un même crochet répété se remplit une seule fois
    champ = lambda m: f'<input class="blanc" data-cle="{r["id"]}-{html.escape(m[1])}" placeholder="{html.escape(m[1])}" aria-label="À décider : {html.escape(m[1])}" size="{max(6, len(m[1]))}" autocomplete="off">'
    return re.sub(r"\[([^\]]+)\]", champ, html.escape(r["regle"], False))
def choix(r):
    return f"""<div class="choix" data-titre="{html.escape(r["titre"])}"><input type="checkbox" id="c-{r["id"]}"{" checked" if r["id"] in DEPART else ""} autocomplete="off"><label for="c-{r["id"]}">{r["titre"]}</label><p class="phrase">{blancs(r)}</p></div>"""
page("/outils/", "Outils : préparer, discuter et relire sa charte IA", "Préparer une première charte IA sans compte et sans IA, organiser la réunion, puis se faire aider par son assistant IA si on le souhaite.", f"""<div class="w page"><h1>Outils</h1><div class="texte"><p>De quoi passer d'une discussion à une règle écrite. Le premier outil marche sans IA. Les suivants s'utilisent dans l'assistant que vous avez déjà, si vous le souhaitez.</p>
<ul class="plan"><li><a href="#composer">Préparer une première version</a>, sans IA</li><li><a href="/atelier/">Organiser la réunion</a>, avec un déroulé de 2 h 30</li><li><a href="#avec-une-ia">Se faire aider par une IA</a>, avec trois textes à copier</li></ul></div>
<section class="outil" id="composer"><h2>Préparer une première version</h2><p class="texte">Cochez les règles qui vous parlent et remplissez les blancs. Nous en avons coché trois pour commencer : une sur le métier, une sur la décision, une sur l'empreinte. Rien n'est envoyé ni enregistré : copiez ou imprimez votre texte avant de fermer la page.</p>
<noscript><p class="texte"><b>Cet outil a besoin de JavaScript.</b> Sans lui, copiez les règles depuis <a href="/charte/">la charte</a>.</p></noscript>
{"".join(f'<fieldset><legend>{s}</legend>' + "".join(choix(r) for r in REGLES if r["sujet"] == s) + "</fieldset>" for s in SUJETS)}
<h3 class="resultat">Votre projet de charte</h3><p class="note" id="reste" aria-live="polite"></p><pre id="projet" tabindex="0" aria-label="Votre projet de charte"></pre>
<p class="actions"><button class="btn" type="button" data-copie="projet" data-sortie>Copier le texte</button> <button class="btn clair" type="button" id="imprimer" data-sortie>Imprimer</button></p>
<p class="texte">C'est un point de départ. La suite se joue dans la discussion : <a href="/atelier/">organiser la réunion</a>.</p></section>
<section class="outil" id="avec-une-ia"><h2>Se faire aider par une IA</h2><div class="texte"><p>Trois textes à copier dans votre assistant. Il vous posera des questions ou relira votre charte. Il peut se tromper : gardez ce qui vous sert, et décidez entre vous.</p>
<p><b>Avant de coller un texte,</b> retirez les noms de personnes, d'entreprise et de clients. Vérifiez aussi que votre employeur permet d'utiliser cet assistant.</p></div></section>
{outil("adapter-la-charte", "Pour commencer")}{outil("preparer-une-discussion", "Avant la réunion")}{outil("relire-ma-charte", "Si vous avez déjà une charte")}
<p class="texte suite">Ces outils sont à l'essai. <a href="{DEPOT}/issues/new/choose">Dites-nous ce qui vous a aidé ou gêné</a>, ou <a href="mailto:{MAIL}?subject=Avis%20sur%20un%20outil">écrivez-nous</a>, sans joindre votre charte.</p></div><script src="/composer.js"></script>{COPIE}""")

# --- La réunion
def document(t):  # titres, listes, paragraphes et tableaux ; les liens vers une règle mènent à la charte
    t = re.sub(r"\]\(\.\./regles/(r-\d+)[^)]*\)", rf"]({URL}/charte/#\1)", t); s = ""
    for b in t.strip().split("\n\n"):
        if b.startswith("## "): s += f"<h2>{ligne(b[3:])}</h2>"
        elif b.startswith("|"):
            l = [[ligne(c.strip()) for c in x.strip("|").split("|")] for x in b.splitlines()]; s += '<div class="tableau"><table><thead><tr>' + "".join(f'<th scope="col">{c}</th>' for c in l[0]) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in x) + "</tr>" for x in l[2:]) + "</tbody></table></div>"
        else: s += f'<div class="texte">{texte(b)}</div>'
    return s.replace(f'href="{URL}/', 'href="/')
titre, suite = (RACINE / "ateliers/ecrire-sa-charte.md").read_text().split("\n\n", 1)
page("/atelier/", "Écrire sa charte IA à plusieurs : déroulé de la réunion", "Le déroulé d'une réunion de 2 h 30 pour écrire une charte IA avec des salariés de métiers différents : avant, pendant, après.", f"""<div class="w page atelier"><h1>{titre[2:]}</h1>{document(suite)}
<p class="actions suite"><a class="btn" href="/outils/#composer">Préparer une première version</a></p></div>""")

# --- Comprendre
R = json.loads((RACINE / "ressources/ressources.json").read_text())
liens = lambda l: "<ul class=liens>" + "".join(f'<li><a href="{x["url"]}">{x["nom"]}</a><span>{x["apport"]}</span></li>' for x in l) + "</ul>"
page("/ressources/", "Comprendre l'IA et la RSE : articles et ressources", "Articles et ressources choisis sur l'IA et la RSE : emploi des jeunes, formation, modèles de charte, dialogue social, droit et empreinte écologique.", f"""<div class="w page"><h1>Comprendre</h1><p class="texte">De quoi se faire un avis avant d'écrire une règle. Liens relus le 1er janvier 2027. Il en manque un ? <a href="mailto:{MAIL}?subject=Proposer%20une%20ressource">Proposez-le</a>.</p>
<h2>L'essentiel, en deux pages courtes</h2><ul class=liens><li><a href="/ressources/impact-social/">L'impact social</a><span>L'emploi, les débutants, et ce qu'une équipe peut faire.</span></li><li><a href="/ressources/impact-environnemental/">L'impact environnemental</a><span>L'électricité, l'eau, et les usages qui pèsent le plus.</span></li></ul><p class="texte">Et pour le détail : <a href="/ressources/ia-et-emploi/">l'IA et l'emploi, à trois, dix et vingt ans</a>.</p>
<h2>Nos articles</h2><p class="texte">Écrits par Pando Studio, qui lance cette démarche et vend aussi du conseil. Les sources sont en fin d'article.</p>{liens(R["articles"])}
{"".join(f"<h2>{t['titre']}</h2>" + liens(t["liens"]) for t in R["themes"])}<p class="texte suite">En dehors de nos articles, ces sites sont indépendants de nous.</p></div>""")
for nom, titre_page, desc in (
    ("impact-social", "L'impact social de l'IA : l'essentiel", "Emploi, débutants, femmes : ce que les études récentes disent de l'impact social de l'IA, ce qu'on ignore encore, et ce qu'une équipe peut faire."),
    ("impact-environnemental", "L'impact environnemental de l'IA : l'essentiel", "Électricité, eau, CO2 : ce que les publications récentes disent de l'impact environnemental de l'IA, et ce qu'une équipe peut faire."),
    ("ia-et-emploi", "IA et emploi : ce que disent les études, avec les chiffres", "L'effet de l'IA sur l'emploi à court, moyen et long terme : les chiffres des études, leurs limites, et ce qu'une équipe peut faire dès maintenant.")):
    titre, suite = (RACINE / f"ressources/{nom}.md").read_text().split("\n\n", 1)
    page(f"/ressources/{nom}/", titre_page, desc, f"""<div class="w page atelier etudes"><p class="num"><a href="/ressources/">Comprendre</a></p><h1>{titre[2:]}</h1>{document(suite)}
<p class="actions suite"><a class="btn" href="/charte/">Lire la charte</a> <a class="btn clair" href="mailto:{MAIL}?subject=Une%20%C3%A9tude%20ou%20une%20erreur">Signaler une étude ou une erreur</a></p><p class="note suite">Sources relues le 1er janvier 2027.</p></div>""")
page("/mentions-legales/", f"Mentions légales : {NOM}", "Éditeur, hébergeur et données personnelles du site ia-rse.fr.", f'''<div class="w page"><h1>Mentions légales</h1><div class="texte">
<h2>Éditeur</h2><p>Pando Studio, société par actions simplifiée au capital de 1 000 €, RCS de Nantes 853 321 040, TVA FR48853321040. Siège social : 40 rue La Tour d'Auvergne, 44200 Nantes. Contact : <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<h2>Directeur de la publication</h2><p>Yacine Arhaliass, président de Pando Studio.</p>
<h2>Hébergement</h2><p>OVH SAS, 2 rue Kellermann, 59100 Roubaix, France. Téléphone : 1007.</p>
<h2>Données personnelles</h2><p>Ce site n'a ni cookie, ni mesure d'audience, ni formulaire. Si vous nous écrivez, Pando Studio utilise votre adresse seulement pour vous répondre. Vous pouvez demander l'accès à vos données, leur correction ou leur suppression à la même adresse, et saisir la CNIL.</p><p>Les contributions faites sur GitHub sont publiques et suivent les règles de GitHub.</p></div></div>''', False)
print("construit", "prod" if PROD else "aperçu", DIST)
