"""Site ia-rse.fr, fabriqué à partir des règles, des outils et des ressources du dépôt.
`python3 site/build.py` pour l'aperçu (non indexé), `--prod` pour la mise en ligne."""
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
<header><div class="w"><a class="nom" href="/">IA-RSE</a><nav aria-label="Navigation"><a href="/charte/">La charte</a><a href="/outils/">Outils</a><a href="/ressources/">Comprendre</a><a href="/#rejoindre">Rejoindre</a></nav></div></header>
<main id="contenu">{corps}</main>
<footer><div class="w"><p>IA-RSE est une démarche ouverte, lancée par <a href="https://pando-studio.com/">Pando Studio</a>.</p><p><a href="{DEPOT}">Dépôt ouvert sur GitHub</a> · <a href="/mentions-legales/">Mentions légales</a></p></div></footer>
</body></html>
'''
    p = DIST / chemin.strip("/") / "index.html"; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(h)
if DIST.exists(): shutil.rmtree(DIST)
DIST.mkdir(); shutil.copy(ICI / "style.css", DIST)
(DIST / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#123c2e"/><path d="M9 9v14M14 23l4.500-14L23 23M15.700 18.500h5.600" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/></svg>')
(DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n" if PROD else "User-agent: *\nDisallow: /\n")
if PROD: (DIST / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{URL}/</loc></url><url><loc>{URL}/charte/</loc></url><url><loc>{URL}/outils/</loc></url><url><loc>{URL}/ressources/</loc></url></urlset>\n')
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

# --- Accueil : l'outil, ce qu'il bouscule, une histoire, une vision, puis la charte qui y répond
SOUCI = {"Apprendre le métier": "Y aura-t-il une place pour les débutants ?", "Décider ensemble": "Qui décide, et qui répond des erreurs ?", "Limiter l'empreinte": "Est-ce que cela vaut l'énergie dépensée ?", "Tenir la charte": "Et dans un an ?"}
sommaire = "".join(f'<div><p class="souci">{SOUCI[s]}</p><h3>{s}</h3><ol start="{[r["n"] for r in REGLES if r["sujet"] == s][0]}">' + "".join(f'<li><a href="/charte/#{r["id"]}">{r["titre"]}</a></li>' for r in REGLES if r["sujet"] == s) + "</ol></div>" for s in SUJETS)
page("/", "IA-RSE : écrire ensemble les règles de l'IA au travail", "Un outil formidable, des risques réels pour l'emploi des jeunes, les compétences et l'écologie. Une charte ouverte de dix règles pour décider ensemble.", f"""
<div class="w hero"><h1><span>L'IA est un outil formidable.</span> <span>Ses risques sont réels.</span> <span>Écrivons les règles ensemble.</span></h1>
<p>Bien utilisée, elle aide à mieux travailler et à progresser. Mal maîtrisée, elle peut fermer la porte aux débutants, faire perdre des savoir-faire et peser sur la planète. IA-RSE propose une charte ouverte pour en décider ensemble, au travail.</p>
<p class="actions"><a class="btn" href="/charte/">Lire la charte</a> <a class="btn clair" href="#rejoindre">Rejoindre le groupe</a></p></div>
<section class="fond" id="pourquoi"><div class="w"><h2>Les jeunes voient déjà les deux côtés</h2><p class="texte">Ils utilisent presque tous l'IA. Ils en attendent beaucoup, et elle les inquiète.</p>
<div class="faces"><div><h3>Ce qu'ils en attendent</h3><p><b>62 %</b> pensent qu'elle leur fera gagner du temps</p><p><b>51 %</b> pensent qu'elle améliorera la qualité de leur travail</p></div>
<div><h3>Ce qui les inquiète</h3><p><b>56 %</b> sont préoccupés par son impact écologique</p><p><b>45 %</b> ont peur qu'elle remplace leur travail, actuel ou futur</p></div></div>
<p class="note">1 000 Français de 18 à 24 ans, octobre 2026. <a href="https://www.ipsos.com/sites/default/files/ct/news/documents/2026-11/ipsos-bva-fjj-macif-barometre-jeunes-entreprise-2026-rapport%20complet.pdf">Enquête Ipsos bva pour la Fondation Jean-Jaurès et la Macif</a>, page 45.</p></div></section>
<section id="enjeux"><div class="w"><h2>Ce qui se joue maintenant</h2><div class="trois">
<div><h3>Qui formera les experts de demain ?</h3><p>Les embauches de jeunes en CDI ont baissé de 28 % dans les métiers les plus exposés à l'IA, contre 8 % dans les moins exposés. La part de l'IA n'est pas établie, mais la question est posée.</p><p class="etat"><a href="https://pando-studio.com/blog/ia-emploi-jeunes-mesures-court-terme/">IA et emploi des jeunes</a></p></div>
<div><h3>Faire avec l'IA, est-ce apprendre ?</h3><p>Parfois oui, parfois non. Sur 18 essais menés avec des adultes, huit montrent un gain une fois l'IA retirée, cinq une perte, cinq aucun écart net.</p><p class="etat"><a href="https://pando-studio.com/blog/ia-formation-adultes/">Ce que montrent les 18 essais</a></p></div>
<div><h3>Quels usages valent leur énergie ?</h3><p>Une question écrite pèse peu, c'est le volume qui compte. Les centres de données du monde, tous usages confondus, ont consommé 17 % d'électricité de plus en 2025.</p><p class="etat"><a href="https://pando-studio.com/engagement-rse/">Le calcul pour une PME</a></p></div></div></div></section>
<section class="fond" id="histoire"><div class="w"><h2>Le même outil, deux histoires</h2><p class="texte">Léa commence dans un cabinet comptable. L'IA saisit désormais les factures, une tâche confiée avant aux débutants.</p><div class="recits">
<div><h3>Personne n'en parle</h3><p>On demande à Léa de contrôler. Elle ne sait pas bien quoi chercher, et son tuteur n'a pas le temps. Elle valide.</p><p>Deux ans plus tard, elle ne voit toujours pas les erreurs. Le cabinet cherche une personne expérimentée, et n'en trouve pas.</p></div>
<div class="oui"><h3>L'équipe en décide</h3><p>Ils écrivent ce que cette tâche apprenait. Chaque semaine, Léa traite quelques factures seule, puis cherche les erreurs que son tuteur a glissées dans d'autres.</p><p>Deux ans plus tard, elle sait quand l'IA se trompe. C'est elle qui l'explique au nouveau.</p></div></div>
<p class="note">Une histoire imaginée, pour montrer le choix. Une règle ne garantit pas la deuxième fin, mais elle oblige à se poser la question.</p></div></section>
<section class="vision"><div class="w"><p>Nous voulons un travail où l'IA aide chacun à progresser, où les débutants gardent une place, et où l'on choisit ce qui vaut l'énergie dépensée.</p><p class="suite-vision">Cela ne viendra pas tout seul. Cela se discute et s'écrit, équipe par équipe.</p></div></section>
<section id="charte"><div class="w"><h2>Notre réponse : une charte à écrire ensemble</h2><p class="texte">Dix règles courtes, à garder, changer ou refuser. Chacune dit pourquoi elle existe, comment la vérifier et ce qu'elle ne règle pas.</p><div class="quatre sommaire">{sommaire}</div>
<p class="etat"><b>Première proposition.</b> Ces règles n'ont pas encore été relues par des personnes extérieures. C'est le travail du premier groupe.</p></div></section>
<section class="fond" id="etapes"><div class="w"><h2>Comment ça marche</h2><div class="quatre">
<div><h3>1. Adapter</h3><p>Vous choisissez trois à cinq règles et préparez une première version avec votre assistant IA.</p><p class="etat"><a href="/outils/#adapter-la-charte">Adapter la charte</a></p></div>
<div><h3>2. Discuter</h3><p>Vous réunissez des métiers différents, débutants compris. Chacun dit ce qu'il garde, change ou refuse.</p><p class="etat"><a href="/outils/#preparer-une-discussion">Préparer une discussion</a> · <a href="{DEPOT}/blob/main/ateliers/ecrire-sa-charte.md">Déroulé de l'atelier</a></p></div>
<div><h3>3. Tenir</h3><p>Chaque année, vous regardez ce qui est appliqué, ce qui manque et ce qui a changé.</p><p class="etat"><a href="/outils/#relire-ma-charte">Relire ma charte</a></p></div>
<div><h3>4. Partager</h3><p>Ce qui a marché ou raté chez vous améliore la charte commune, sans nommer votre entreprise.</p><p class="etat"><a href="{DEPOT}/blob/main/CONTRIBUTING.md">Contribuer</a></p></div></div></div></section>
<section id="rejoindre"><div class="w deux"><h2>Rejoindre le premier groupe</h2><div class="texte"><p>Nous cherchons huit à douze personnes de métiers différents : salariés, élus, tuteurs, responsables RSE, dirigeants. Pas besoin d'être spécialiste de l'IA.</p>
<p>Une heure en ligne par mois, autour d'une règle. Chacun dit ce qui marcherait ou non chez lui, et le texte change. La date sera fixée avec les premiers inscrits.</p>
<p><a class="btn" href="mailto:{MAIL}?subject=Rejoindre%20IA-RSE&body=Mon%20m%C3%A9tier%20%3A%0A%0ALa%20r%C3%A8gle%20qui%20m%27int%C3%A9resse%20%3A%0A">Écrire pour rejoindre</a></p>
<p>Vous préférez écrire ? Proposez un changement dans <a href="{DEPOT}/blob/main/CONTRIBUTING.md">le dépôt ouvert</a>, ou par e-mail.</p>
<p class="note">Ne racontez pas ici une situation personnelle au travail : ce message est lu par Pando Studio. Un espace pour les questions du terrain viendra plus tard, avec des relecteurs indépendants.</p></div></div></section>
<section class="fond" id="qui"><div class="w deux"><h2>Qui est derrière ?</h2><div class="texte"><p>Pando Studio lance la démarche. C'est une société de conseil et de formation en IA, et elle compte s'en servir dans ses missions. Voici donc nos règles :</p>
<ul><li>Aucun texte issu d'une mission n'est publié sans l'accord écrit de l'entreprise.</li><li>Rejoindre la démarche n'entraîne aucune relance commerciale.</li><li>Les remontées des salariés ne passeront jamais par Pando Studio.</li><li>Les textes sont libres, et chacun peut s'en servir sans nous.</li><li>Le nom et le site iront à une association si d'autres que nous s'engagent.</li></ul></div></div></section>""")

# --- La charte
def regle(r):
    return f"""<article class="regle" id="{r['id']}"><p class="num">Règle {r['n']}</p><h3>{r['titre']}</h3><p class="demande">{r['question']}</p>
<blockquote id="t-{r['id']}">{html.escape(r['regle'], False)}</blockquote><p><button class="copier" type="button" data-copie="t-{r['id']}" aria-label="Copier la règle {r['n']}">Copier la règle</button></p>
<details><summary>Pourquoi, comment vérifier, ses limites</summary><h4>Pourquoi</h4>{texte(r['Pourquoi'])}<h4>Comment vérifier</h4>{texte(r['Comment vérifier'])}<h4>Ce que la règle ne fait pas</h4>{texte(r['Ce que la règle ne fait pas'])}<h4>Pour aller plus loin</h4>{texte(r['Pour aller plus loin'])}<p><a href="{DEPOT}/blob/main/regles/{r['fichier']}">Proposer un changement</a></p></details></article>"""
page("/charte/", "Charte IA et RSE : dix règles à adapter", "Dix règles libres pour une charte IA : tâches des débutants, temps du tuteur, avis des salariés, données, relecture humaine, empreinte écologique.", f"""<div class="w page"><h1>La charte</h1><div class="texte"><p>Dix règles à copier, à changer ou à refuser. Les [crochets] indiquent ce que votre équipe doit décider. Une petite équipe peut commencer par trois règles.</p>
<p><b>Première proposition, version 0.1.</b> Aucune personne extérieure ne l'a encore relue. Ce n'est pas un conseil juridique. Selon son contenu, une charte peut devoir suivre les règles du règlement intérieur et passer devant le CSE : voyez un juriste.</p>
<p class="actions"><button class="btn" type="button" data-copie="charte-entiere">Copier les dix règles</button> <a class="btn clair" href="/outils/#adapter-la-charte">L'adapter avec une IA</a></p></div><pre id="charte-entiere" hidden>{html.escape(CHARTE)}</pre>
{"".join(f"<h2 class='sujet'>{s}</h2>" + "".join(regle(r) for r in REGLES if r["sujet"] == s) for s in SUJETS)}
<p class="texte suite">Une règle manque, ou ne marcherait pas chez vous ? <a href="{DEPOT}/issues/new/choose">Dites-le dans le dépôt</a> ou <a href="mailto:{MAIL}?subject=R%C3%A8gle%20IA-RSE">par e-mail</a>.</p></div>
<script>function ouvrir(){{const r=document.getElementById(location.hash.slice(1));if(r&&r.matches(".regle"))r.querySelector("details").open=true}}ouvrir();addEventListener("hashchange",ouvrir)</script>{COPIE}""")

# --- Les outils
def outil(nom, etape):
    t = (RACINE / "outils" / f"{nom}.md").read_text()
    champ = lambda c: html.escape(re.search(rf"^{c}: (.+)$", t, re.M)[1], False)
    consigne = html.escape(re.search(r"```text\n(.*?)```", t, re.S)[1].strip().replace("[collez ici les règles de ia-rse.fr/charte]", CHARTE))
    return f"""<section class="outil" id="{nom}"><p class="num">{etape}</p><h2>{champ("titre")}</h2><p class="texte">{champ("resume")}</p>
<pre id="c-{nom}" tabindex="0" aria-label="Consigne : {champ("titre")}">{consigne}</pre><p><button class="btn" type="button" data-copie="c-{nom}">Copier la consigne</button></p>
<p class="texte"><b>Ses limites.</b> {html.escape(t.split("## Ce que l'outil ne fait pas")[1].strip(), False)}</p></section>"""
page("/outils/", "Outils IA : adapter, discuter et relire sa charte", "Trois consignes libres à coller dans votre assistant IA : adapter la charte, préparer une discussion, relire une charte existante.", f"""<div class="w page"><h1>Outils</h1><div class="texte"><p>Trois consignes à copier dans l'assistant IA que vous utilisez déjà, une par étape. Rien à installer, et rien n'est envoyé à IA-RSE.</p>
<p><b>Avant de coller un texte,</b> retirez les noms de personnes, d'entreprise et de clients. Vérifiez aussi que votre employeur permet d'utiliser cet assistant.</p>
<p>L'IA peut se tromper. Ces outils préparent une discussion. Ils ne remplacent ni un juriste, ni la consultation du CSE, ni l'avis des personnes concernées.</p></div>
{outil("adapter-la-charte", "Étape 1")}{outil("preparer-une-discussion", "Étape 2")}{outil("relire-ma-charte", "Étape 3, ou si vous avez déjà une charte")}
<p class="texte suite">Ces outils sont à l'essai. <a href="{DEPOT}/issues/new/choose">Dites-nous ce qui a raté</a>, ou <a href="mailto:{MAIL}?subject=Outil%20IA-RSE">écrivez-nous</a>, sans joindre votre charte.</p></div>{COPIE}""")

# --- Comprendre
R = json.loads((RACINE / "ressources/ressources.json").read_text())
liens = lambda l: "<ul class=liens>" + "".join(f'<li><a href="{x["url"]}">{x["nom"]}</a><span>{x["apport"]}</span></li>' for x in l) + "</ul>"
page("/ressources/", "Comprendre l'IA et la RSE : articles et ressources", "Articles et ressources choisis sur l'IA et la RSE : emploi des jeunes, formation, modèles de charte, dialogue social, droit et empreinte écologique.", f"""<div class="w page"><h1>Comprendre</h1><p class="texte">De quoi se faire un avis avant d'écrire une règle. Liens relus le 1er janvier 2027. Il en manque un ? <a href="mailto:{MAIL}?subject=Ressource%20IA-RSE">Proposez-le</a>.</p>
<h2>Nos articles</h2><p class="texte">Écrits par Pando Studio, qui lance cette démarche et vend aussi du conseil. Les sources sont en fin d'article.</p>{liens(R["articles"])}
{"".join(f"<h2>{t['titre']}</h2>" + liens(t["liens"]) for t in R["themes"])}<p class="texte suite">En dehors de nos articles, ces sites sont indépendants de nous.</p></div>""")
page("/mentions-legales/", "Mentions légales : IA-RSE", "Éditeur, hébergeur et données personnelles du site ia-rse.fr.", f'''<div class="w page"><h1>Mentions légales</h1><div class="texte">
<h2>Éditeur</h2><p>Pando Studio, société par actions simplifiée au capital de 1 000 €, RCS de Nantes 853 321 040, TVA FR48853321040. Siège social : 40 rue La Tour d'Auvergne, 44200 Nantes. Contact : <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<h2>Directeur de la publication</h2><p>Yacine Arhaliass, président de Pando Studio.</p>
<h2>Hébergement</h2><p>OVH SAS, 2 rue Kellermann, 59100 Roubaix, France. Téléphone : 1007.</p>
<h2>Données personnelles</h2><p>Ce site n'a ni cookie, ni mesure d'audience, ni formulaire. Si vous nous écrivez, Pando Studio utilise votre adresse seulement pour vous répondre. Vous pouvez demander l'accès à vos données, leur correction ou leur suppression à la même adresse, et saisir la CNIL.</p><p>Les contributions faites sur GitHub sont publiques et suivent les règles de GitHub.</p></div></div>''', False)
print("construit", "prod" if PROD else "aperçu", DIST)
