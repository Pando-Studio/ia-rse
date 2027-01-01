// Première version d'une charte, sans IA. Tout reste dans la page : aucun envoi, aucun enregistrement.
const C = document.getElementById("composer"), sortie = document.getElementById("projet"), reste = document.getElementById("reste");
const phrase = r => [...r.querySelector(".phrase").childNodes].map(n => n.nodeName === "INPUT" ? (n.value.trim() || `[${n.placeholder}]`) : n.textContent).join("");
function ecrire() {
  const choisies = [...C.querySelectorAll(".choix")].filter(r => r.querySelector("[type=checkbox]").checked);
  const vides = new Set(choisies.flatMap(r => [...r.querySelectorAll(".blanc")].filter(i => !i.value.trim()).map(i => i.dataset.cle))).size;
  sortie.textContent = choisies.length
    ? "Notre charte IA : projet à discuter\n\n" + choisies.map((r, i) => `${i + 1}. ${r.dataset.titre}\n${phrase(r)}`).join("\n\n") + "\n\nDiscuté le : ....................   Avec : ....................\nÀ relire le : ....................\n\nÀ partir des règles libres de ia-rse.fr. Ce projet ne remplace ni la consultation du CSE, ni un accord négocié, ni l'avis d'un juriste."
    : "Choisissez au moins une règle.";
  reste.textContent = !choisies.length ? "" : `${choisies.length} règle${choisies.length > 1 ? "s" : ""}. ` + (vides ? `Il reste ${vides} point${vides > 1 ? "s" : ""} à décider, gardé${vides > 1 ? "s" : ""} entre [crochets]. Vous pouvez aussi en décider pendant la discussion.` : "Tous les points sont remplis.");
  C.querySelectorAll("[data-sortie]").forEach(b => b.disabled = !choisies.length);
}
C.addEventListener("input", e => {
  if (e.target.matches(".blanc")) C.querySelectorAll(`[data-cle="${e.target.dataset.cle}"]`).forEach(i => { if (i !== e.target) i.value = e.target.value; });
  ecrire();
});
document.getElementById("imprimer").onclick = () => { document.body.classList.add("projet-seul"); print(); };
addEventListener("afterprint", () => document.body.classList.remove("projet-seul"));
ecrire();
