#!/usr/bin/env python3
"""Générateur de visuels Fixytes (posts 1080x1350 et stories 1080x1920).

Usage :
    python3 social-kit/render.py spec.json dossier_de_sortie/

spec.json est une liste de visuels. Chaque visuel a un "id" (nom du fichier PNG),
une "mise_en_page" et ses champs. Voir social-kit/README.md pour le détail.

Charte (artefact « Fixytes — Templates Instagram & Facebook ») :
  Prune #5A4B50 · Sable #D8B285 · Crème #F2F0D7 · Lin #ECE4C6 · Texte doux #6E5F63
  Police Rubik : titres en 800 italique, texte en 400/500.
  Tag en haut à gauche, coin sable en haut à droite, liseré sable en bas,
  pied de page « fixytes.fr » + logo en bas à droite.
"""
import html
import json
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent
ASSETS = KIT / "assets"

PRUNE, SABLE, CREME, LIN, DOUX, CADRE = "#5A4B50", "#D8B285", "#F2F0D7", "#ECE4C6", "#6E5F63", "#E4DDC0"

FONT_FACES = "\n".join(
    f"@font-face{{font-family:Rubik;font-weight:{w};font-style:{s};"
    f"src:url('{(ASSETS / f'rubik-latin-{w}-{s}.woff2').as_uri()}') format('woff2');}}"
    for w, s in [(400, "normal"), (500, "normal"), (700, "normal"), (800, "normal"), (700, "italic"), (800, "italic")]
)


def e(text):
    """Échappe le texte et garde les retours à la ligne."""
    return html.escape(str(text or "")).replace("\n", "<br>")


def theme(t):
    if t == "fonce":
        return dict(bg=PRUNE, titre=CREME, texte=LIN, accent=SABLE, tag_bg=SABLE, tag_fg=PRUNE,
                    logo="logo-fond-fonce.png", pied=CREME, pied2=LIN, boite=CREME, boite_txt=PRUNE, boite_acc=PRUNE)
    return dict(bg=CREME, titre=PRUNE, texte=DOUX, accent=SABLE, tag_bg=PRUNE, tag_fg=SABLE,
                logo="logo-fond-clair.png", pied=PRUNE, pied2=DOUX, boite=PRUNE, boite_txt=CREME, boite_acc=SABLE)


def cadre(th, w, h):
    """Fond, coin sable, liseré, tag : la signature commune à tous les visuels."""
    return (f'<div style="position:absolute;inset:0;background:{th["bg"]}"></div>'
            f'<div style="position:absolute;right:0;top:0;width:200px;height:200px;background:{SABLE};'
            f'clip-path:polygon(0 0,100% 0,100% 100%)"></div>'
            f'<div style="position:absolute;left:0;right:0;bottom:0;height:14px;background:{SABLE}"></div>')


def tag(th, texte):
    return (f'<div style="position:absolute;left:80px;top:80px;background:{th["tag_bg"]};color:{th["tag_fg"]};'
            f'font-weight:800;font-style:italic;font-size:34px;letter-spacing:3px;padding:12px 26px">'
            f'{e(texte).upper()}</div>')


def pied(th, h):
    top = h - 210
    return (f'<div style="position:absolute;left:80px;top:{top}px;width:920px;display:flex;align-items:center;'
            f'justify-content:space-between"><div style="display:flex;flex-direction:column;gap:4px">'
            f'<div style="font-size:38px;font-weight:700;color:{th["pied"]}">fixytes.fr</div>'
            f'<div style="font-size:26px;color:{th["pied2"]}">Dépannage informatique à domicile · Béziers</div></div>'
            f'<img src="{(ASSETS / th["logo"]).as_uri()}" style="width:190px;height:119px;object-fit:contain"></div>')


def barre():
    return f'<div style="width:120px;height:8px;background:{SABLE};margin-top:26px"></div>'


# ---------- mises en page ----------

def astuce(v, th, h):
    """Numéro géant + question + réponse courte. Le format phare."""
    num = f'<div style="font-size:120px;font-weight:800;font-style:italic;color:{SABLE};line-height:1">{e(v["numero"])}</div>' if v.get("numero") else ""
    return (f'<div style="position:absolute;left:80px;top:250px;width:900px">{num}'
            f'<div style="font-size:{v.get("taille_titre", 66)}px;font-weight:800;font-style:italic;color:{th["titre"]};'
            f'line-height:1.08;margin-top:{26 if num else 0}px">{e(v["titre"])}</div>{barre()}'
            f'<p style="margin:34px 0 0;font-size:36px;line-height:1.4;color:{th["texte"]}">{e(v.get("texte"))}</p></div>')


def etapes(v, th, h):
    """Titre + 3 à 4 étapes numérotées dans des carrés prune."""
    items = "".join(
        f'<div style="display:flex;gap:30px;align-items:center"><div style="flex-shrink:0;width:96px;height:96px;'
        f'background:{th["boite"]};color:{th["boite_acc"]};display:flex;align-items:center;justify-content:center;'
        f'font-size:54px;font-weight:800;font-style:italic">{i}</div>'
        f'<div style="font-size:36px;line-height:1.3;font-weight:500;color:{th["titre"]}">{e(t)}</div></div>'
        for i, t in enumerate(v["etapes"], 1))
    return (f'<div style="position:absolute;left:80px;top:220px;width:900px">'
            f'<div style="font-size:{v.get("taille_titre", 62)}px;font-weight:800;font-style:italic;color:{th["titre"]};line-height:1.08">{e(v["titre"])}</div>{barre()}</div>'
            f'<div style="position:absolute;left:80px;top:{v.get("haut_liste", 560)}px;width:920px;display:flex;flex-direction:column;gap:38px">{items}</div>')


def eviter_faire(v, th, h):
    """Deux colonnes : À éviter / Le bon réflexe."""
    croix = '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
    coche = '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12.5l5 5L20 6.5"/></svg>'
    num = f'<div style="font-size:110px;font-weight:800;font-style:italic;color:{SABLE};line-height:1">{e(v["numero"])}</div>' if v.get("numero") else ""
    return (f'<div style="position:absolute;left:80px;top:220px;width:900px">{num}'
            f'<div style="font-size:{v.get("taille_titre", 58)}px;font-weight:800;font-style:italic;color:{th["titre"]};line-height:1.1;margin-top:{22 if num else 0}px">{e(v["titre"])}</div></div>'
            f'<div style="position:absolute;left:80px;top:{v.get("haut_colonnes", 600)}px;width:920px;display:grid;grid-template-columns:1fr 1fr;gap:30px">'
            f'<div style="border:3px solid {th["titre"]};padding:30px;display:flex;flex-direction:column;gap:16px">'
            f'<div style="display:flex;align-items:center;gap:12px;color:{th["titre"]};font-size:28px;font-weight:800;letter-spacing:2px">{croix}À ÉVITER</div>'
            f'<div style="font-size:31px;line-height:1.35;color:{th["texte"]}">{e(v["eviter"])}</div></div>'
            f'<div style="background:{th["boite"]};padding:30px;display:flex;flex-direction:column;gap:16px">'
            f'<div style="display:flex;align-items:center;gap:12px;color:{th["boite_acc"]};font-size:28px;font-weight:800;letter-spacing:2px">{coche}LE BON RÉFLEXE</div>'
            f'<div style="font-size:31px;line-height:1.35;color:{th["boite_txt"]}">{e(v["faire"])}</div></div></div>')


def liste(v, th, h):
    """Titre + liste à puces carrées sable (services, signes, checklist)."""
    items = "".join(
        f'<div style="display:flex;gap:24px;align-items:flex-start"><div style="flex-shrink:0;width:20px;height:20px;'
        f'margin-top:14px;background:{SABLE}"></div><div style="font-size:36px;line-height:1.35;color:{th["titre"]}">{e(t)}</div></div>'
        for t in v["points"])
    note = (f'<p style="margin:0;font-size:30px;line-height:1.4;color:{th["texte"]}">{e(v["note"])}</p>' if v.get("note") else "")
    return (f'<div style="position:absolute;left:80px;top:220px;width:900px">'
            f'<div style="font-size:{v.get("taille_titre", 62)}px;font-weight:800;font-style:italic;color:{th["titre"]};line-height:1.08">{e(v["titre"])}</div>{barre()}</div>'
            f'<div style="position:absolute;left:80px;top:{v.get("haut_liste", 540)}px;width:920px;display:flex;flex-direction:column;gap:26px">{items}'
            f'<div style="height:10px"></div>{note}</div>')


def chiffre(v, th, h):
    """Nouveau : un chiffre ou un mot géant qui accroche, puis l'explication."""
    return (f'<div style="position:absolute;left:70px;top:230px;width:940px;font-size:{v.get("taille_chiffre", 220)}px;'
            f'font-weight:800;font-style:italic;color:{SABLE};line-height:1;letter-spacing:-4px">{e(v["chiffre"])}</div>'
            f'<div style="position:absolute;left:80px;top:{v.get("haut_texte", 520)}px;width:900px">'
            f'<div style="font-size:{v.get("taille_titre", 58)}px;font-weight:800;font-style:italic;color:{th["titre"]};line-height:1.1">{e(v["titre"])}</div>{barre()}'
            f'<p style="margin:30px 0 0;font-size:34px;line-height:1.4;color:{th["texte"]}">{e(v.get("texte"))}</p></div>')


def vrai_faux(v, th, h):
    """Nouveau : une idée reçue barrée, puis la réalité."""
    verdict = v.get("verdict", "FAUX")
    return (f'<div style="position:absolute;left:80px;top:240px;width:900px">'
            f'<div style="font-size:30px;letter-spacing:4px;font-weight:700;color:{SABLE}">IDÉE REÇUE</div>'
            f'<div style="font-size:{v.get("taille_titre", 58)}px;font-weight:800;font-style:italic;color:{th["titre"]};line-height:1.1;margin-top:14px">« {e(v["idee"])} »</div></div>'
            f'<div style="position:absolute;left:80px;top:{v.get("haut_reponse", 620)}px;width:920px;background:{th["boite"]};padding:44px 50px;box-sizing:border-box">'
            f'<div style="display:inline-block;background:{SABLE};color:{PRUNE};font-size:40px;font-weight:800;font-style:italic;letter-spacing:3px;padding:6px 22px">{e(verdict)}</div>'
            f'<p style="margin:26px 0 0;font-size:36px;line-height:1.4;color:{th["boite_txt"]}">{e(v["reponse"])}</p></div>')


def citation(v, th, h):
    """Nouveau : une phrase forte (offre, rappel, message de saison) encadrée à la signature photo."""
    return (f'<div style="position:absolute;left:110px;top:{v.get("haut", 300)}px;width:860px;height:{v.get("hauteur_cadre", 560)}px">'
            f'<div style="position:absolute;inset:0;transform:translate(14px,14px);background:{PRUNE}"></div>'
            f'<div style="position:absolute;inset:0;transform:translate(-14px,-14px);border:3px solid {SABLE}"></div>'
            f'<div style="position:absolute;inset:0;background:{LIN};display:flex;flex-direction:column;justify-content:center;padding:60px;box-sizing:border-box">'
            f'<div style="font-size:{v.get("taille_titre", 60)}px;font-weight:800;font-style:italic;color:{PRUNE};line-height:1.12">{e(v["titre"])}</div>'
            f'<div style="width:120px;height:8px;background:{SABLE};margin:28px 0"></div>'
            f'<p style="margin:0;font-size:34px;line-height:1.4;color:{DOUX}">{e(v.get("texte"))}</p></div></div>')


def bon(v, th, h):
    """Offre ou bon cadeau : carte découpée avec montant à droite."""
    return (f'<div style="position:absolute;left:80px;top:220px;width:860px">'
            f'<div style="font-size:{v.get("taille_titre", 60)}px;font-weight:800;font-style:italic;color:{th["titre"]};line-height:1.05">{e(v["titre"])}</div>{barre()}</div>'
            f'<div style="position:absolute;left:80px;top:{v.get("haut_carte", 450)}px;width:920px;height:500px;background:{th["boite"]};display:flex">'
            f'<div style="flex:1;padding:50px;display:flex;flex-direction:column;justify-content:space-between">'
            f'<div style="font-size:30px;letter-spacing:6px;font-weight:700;color:{th["boite_acc"]}">{e(v.get("etiquette", "BON CADEAU")).upper()}</div>'
            f'<div style="font-size:52px;font-weight:800;font-style:italic;color:{th["boite_txt"]};line-height:1.1">{e(v["offre"])}</div>'
            f'<div style="font-size:26px;color:{th["boite_txt"]}">{e(v.get("validite"))}</div></div>'
            f'<div style="width:280px;border-left:4px dashed {th["bg"]};background:{SABLE};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;color:{PRUNE}">'
            f'<div style="font-size:96px;font-weight:800">{e(v["montant"])}</div><div style="font-size:30px;font-weight:700">{e(v.get("sous_montant", "OFFERT"))}</div></div></div>')


MISES_EN_PAGE = dict(bon=bon, astuce=astuce, etapes=etapes, eviter_faire=eviter_faire, liste=liste,
                     chiffre=chiffre, vrai_faux=vrai_faux, citation=citation)


def page(v):
    w = 1080
    h = 1920 if v.get("format") == "story" else 1350
    th = theme(v.get("theme", "clair"))
    corps = MISES_EN_PAGE[v["mise_en_page"]](v, th, h)
    return w, h, (f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><style>{FONT_FACES}'
                  f'body{{margin:0}}*{{box-sizing:border-box}}</style></head><body>'
                  f'<div style="position:relative;overflow:hidden;width:{w}px;height:{h}px;font-family:Rubik,sans-serif;color:{PRUNE}">'
                  f'{cadre(th, w, h)}{tag(th, v["tag"])}{corps}{pied(th, h)}</div></body></html>')


# Logos déjà présents dans l'artefact de templates (/_blob/<id>)
ARTEFACT_LOGOS = {"logo-fond-clair.png": "/_blob/b90d0a51c35e4f71f906a8e04726bf8e",
                  "logo-fond-fonce.png": "/_blob/3b6e1b83e9d2f800a9b77a72b6ad6a58"}
GOOGLE_FONTS = ("https://fonts.googleapis.com/css2?family=Rubik:ital,wght@0,400;0,500;0,700;0,800;"
                "1,700;1,800&amp;display=swap")


def planche(v):
    """Version « planche » du visuel pour l'artefact Design (fichier .dc.html)."""
    w, h, doc = page(v)
    corps = doc.split("<body>", 1)[1].rsplit("</body>", 1)[0]
    for nom, blob in ARTEFACT_LOGOS.items():
        corps = corps.replace((ASSETS / nom).as_uri(), blob)
    titre = html.escape(v["id"])
    return w, h, (f'<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n<title>{titre}</title>\n'
                  f'<script src="./support.js"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n'
                  f'<link rel="stylesheet" href="{GOOGLE_FONTS}">\n<style>\nbody{{margin:0}}\n'
                  f'a{{color:#5A4B50}}a:hover{{color:#3E3337}}\n</style>\n</helmet>\n{corps}\n</x-dc>\n'
                  f'<script type="text/x-dc" data-dc-script data-props=\'{{"$preview":{{"width":{w},"height":{h}}}}}\'>\n'
                  f'class Component extends DCLogic {{\nrenderVals() {{ return {{}}; }}\n}}\n</script>\n</body>\n</html>\n')


def main():
    if sys.argv[1] == "--planches":
        # python3 kit/render.py --planches spec.json dossier/ : écrit les .dc.html pour l'artefact
        spec = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
        out = Path(sys.argv[3]).resolve(); out.mkdir(parents=True, exist_ok=True)
        for v in spec:
            nom = "Pub-" + v["id"] + ".dc.html"
            (out / nom).write_text(planche(v)[2], encoding="utf-8")
            print(nom)
        return
    from playwright.sync_api import sync_playwright
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = Path(sys.argv[2]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        for v in spec:
            w, h, doc = page(v)
            tmp = out / f'.{v["id"]}.html'
            tmp.write_text(doc, encoding="utf-8")
            pg = b.new_page(viewport={"width": w, "height": h})
            pg.goto(tmp.as_uri())
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(200)
            # Contrôle : aucun texte ne doit déborder sur le pied de page.
            overflow = pg.evaluate(f"""() => {{
                const lim = {h} - 215; let bad = [];
                document.querySelectorAll('p,div').forEach(n => {{
                  if (!n.children.length && n.innerText.trim() && n.getBoundingClientRect().bottom > lim
                      && !n.closest('[data-pied]') && n.innerText.indexOf('fixytes.fr') < 0
                      && n.innerText.indexOf('Dépannage informatique') < 0) bad.push(n.innerText.slice(0,40));
                }}); return bad; }}""")
            pg.screenshot(path=str(out / f'{v["id"]}.png'))
            pg.close()
            tmp.unlink()
            print(f'{v["id"]}.png', "⚠ DÉBORDE : " + " | ".join(overflow) if overflow else "ok")
        b.close()


if __name__ == "__main__":
    main()
