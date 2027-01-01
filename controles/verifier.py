"""Contrôles avant publication. Python seul, rien à installer : python3 controles/verifier.py"""
import json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent; err = []
def champs(t):
    m = re.match(r"---\n(.*?)\n---\n", t, re.S)
    return dict(l.split(": ", 1) for l in m[1].splitlines() if ": " in l) if m else {}
ids = set()
for f in sorted((R / "regles").glob("r-*.md")):
    t = f.read_text(); c = champs(t); manque = [k for k in ("id", "titre", "sujet", "etat", "version", "date", "relu_par") if not c.get(k)]
    if manque: err.append(f"{f.name} : champs absents {manque}"); continue
    if not f.name.startswith(c["id"] + "-"): err.append(f"{f.name} : le nom du fichier ne suit pas l'identifiant {c['id']}")
    if c["id"] in ids: err.append(f"{f.name} : identifiant déjà pris")
    ids.add(c["id"])
    if c["etat"] not in ("proposition", "relue", "retirée"): err.append(f"{f.name} : état inconnu {c['etat']}")
    if c["etat"] == "relue" and c["relu_par"].startswith("personne"): err.append(f"{f.name} : relue, mais par qui ?")
    regle = re.search(r"## La règle\n\n> (.+)", t)
    if not regle: err.append(f"{f.name} : bloc « La règle » absent")
    elif len(regle[1].split()) > 60: err.append(f"{f.name} : règle de {len(regle[1].split())} mots, 60 au plus")
    for bloc in ("Pourquoi", "Comment vérifier", "Ce que la règle ne fait pas", "Pour aller plus loin"):
        if f"## {bloc}\n" not in t: err.append(f"{f.name} : bloc « {bloc} » absent")
urls = set()
D = json.loads((R / "ressources/ressources.json").read_text())
for th in [{"liens": D["articles"]}] + D["themes"]:
    for l in th["liens"]:
        if not l["url"].startswith("https://") or not l["nom"] or not l["apport"]: err.append(f"ressource incomplète : {l}")
        if l["url"] in urls: err.append(f"ressource en double : {l['url']}")
        urls.add(l["url"])
permis = {"contact@pando-studio.com"}
for f in R.rglob("*"):
    rel = f.relative_to(R)
    if not f.is_file() or rel.parts[0] in (".git", "LICENSES") or "dist" in rel.parts or f.suffix not in (".md", ".json", ".py", ".yml", ".css"): continue
    t = f.read_text()
    for m in re.findall(r"[\w.+-]+@[\w-]+\.[a-z]{2,}", t):
        if m not in permis: err.append(f"{rel} : adresse e-mail à retirer")
    if re.search(r"(?<!\d)0[1-9](?:[ .]?\d\d){4}(?!\d)", t): err.append(f"{rel} : numéro de téléphone à retirer")
    if re.search("[\u2013\u2014]", t): err.append(f"{rel} : tiret long")
    if f.suffix == ".md":
        for l in re.findall(r"\]\(([^)#]+)", t):
            if not re.match(r"https?:|mailto:|(\.\./)+issues", l) and not (f.parent / l).exists(): err.append(f"{rel} : lien cassé {l}")
EVITER = r"\b(formidable|révolution\w*|incontournable|booster|juniors?|talents?|rentab\w+|performance|IA verte|certifiée?|gain de productivité)\b"  # voir LANGAGE.md
for f in [R / "site/build.py", R / "README.md", *(R / "regles").glob("*.md"), *(R / "outils").glob("*.md"), *(R / "ateliers").glob("*.md"), *(R / "ressources").glob("*.md")]:
    for m in re.findall(EVITER, f.read_text(), re.I): err.append(f"{f.relative_to(R)} : mot à éviter « {m} »")
print("\n".join(err) or f"Tout est bon : {len(ids)} règles, {len(urls)} ressources."); sys.exit(bool(err))
