"""Fabrique exemples.json et la version autonome (un seul fichier, avec les exemples).

Usage : python3 outils/construire.py
"""
import json, math, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
P, B = "#3b0a1f", "#fffdfb"

def t(c, s): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 250 200"><rect width="250" height="200" fill="{c}"/>{s}</svg>'
def sch(h, s): return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 {h}" font-family="Helvetica,Arial,sans-serif" '
                       f'font-size="20" fill="{P}"><rect width="640" height="{h}" fill="#fff"/>{s}</svg>')
def poly(n, cx, cy, r, pas=1):
    p = [(cx + r*math.sin(2*math.pi*k*pas/n), cy - r*math.cos(2*math.pi*k*pas/n)) for k in range(n)]
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in p)

emeu = f'''<path d="M0 160h250v40H0z" fill="#e9a13b"/><circle cx="44" cy="44" r="21" fill="#ffd9a0"/>
<g stroke="{P}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none"><path d="M98 128l-8 26 6 30h14M126 128l8 26-6 30h14"/></g>
<path d="M50 118c0-38 44-50 82-40 18 5 26 18 22 32-6 24-34 34-60 32-26-1-44-6-44-24z" fill="{P}"/>
<path d="M136 96c14-12 16-34 14-58" stroke="{P}" stroke-width="13" fill="none" stroke-linecap="round"/><ellipse cx="156" cy="32" rx="17" ry="12" fill="{P}"/>
<path d="M170 28l18 7-18 5z" fill="#ffd9a0"/><circle cx="160" cy="29" r="3.5" fill="#fff"/><path d="M62 112c18-14 38-18 60-14M70 126c16-9 32-12 50-9" stroke="#8a3a52" stroke-width="4" fill="none"/>'''
wombat = f'''<path d="M0 150h250v50H0z" fill="#1c5c33"/><path d="M36 122c0-42 40-58 82-56 22-14 58-10 68 16 8 22-4 42-24 46v24h-22v-18H86v18H62v-22c-16 0-26-2-26-8z" fill="#8b5e3c"/>
<circle cx="140" cy="62" r="11" fill="#6d4527"/><circle cx="172" cy="66" r="10" fill="#6d4527"/><circle cx="162" cy="90" r="5" fill="{P}"/><ellipse cx="184" cy="100" rx="9" ry="7" fill="{P}"/>
<g fill="#e9c46a"><path d="M20 156h24v24H20zM50 156h24v24H50zM35 130h24v24H35z"/></g><g fill="#c39a3c"><path d="M37 156h7v24h-7zM67 156h7v24h-7zM52 130h7v24h-7z"/></g>'''
def carte(a, sym, col): return f'<g transform="rotate({a} 125 210)"><rect x="92" y="48" width="66" height="96" rx="7" fill="{B}" stroke="{P}" stroke-width="3"/><path transform="translate(125 96)" d="{sym}" fill="{col}"/></g>'
COEUR = "M0 22C-30 0-20-20-9-20c6 0 9 6 9 9 0-3 3-9 9-9 11 0 21 20 0 42z"; CAR = "M0-24L17 0 0 24-17 0z"
PIQUE = "M0-24C30 2 16 16 3 8l5 16H-8L-3 8C-16 16-30 2 0-24z"
cartes = carte(-36, PIQUE, P) + carte(-12, COEUR, "#c4342d") + carte(12, PIQUE, P) + carte(36, CAR, "#c4342d")
gone = f'<polygon points="{poly(17,125,100,82)}" fill="#fff" fill-opacity=".16" stroke="#fff" stroke-width="4"/><polygon points="{poly(17,125,100,82,6)}" fill="none" stroke="#ffd166" stroke-width="2.5" stroke-linejoin="round"/>'
venus = f'''<g fill="#fff"><circle cx="30" cy="30" r="2.5"/><circle cx="70" cy="60" r="2"/><circle cx="225" cy="30" r="2.5"/><circle cx="215" cy="165" r="2"/><circle cx="100" cy="22" r="2"/></g><circle cx="0" cy="200" r="66" fill="#ffc53d"/>
<circle cx="145" cy="98" r="58" fill="#f0a35e"/><path d="M92 76c30-14 70 12 106 0M88 100c36-12 72 14 115 2M94 126c30-10 60 10 98-2" stroke="#fbd9a8" stroke-width="8" fill="none" stroke-linecap="round"/>
<path d="M196 28a88 88 0 0 0-104 0" stroke="#fff" stroke-width="5" fill="none"/><path d="M84 34l22 2-10-20z" fill="#fff"/>'''
oxford = f'''<path d="M0 162h250v38H0z" fill="#7d1f1b"/><path d="M34 162V74h50v88zM30 74l29-46 29 46z" fill="{B}"/><path d="M50 162v-24a9 9 0 0 1 18 0v24zM52 92h14v22H52z" fill="{P}"/>
<path d="M116 162v-22h12v-20h12v-20h12V80h36v20h12v20h12v20h12v22z" fill="#ffd166"/><path d="M160 162V80h20v82z" fill="#d9962b"/><path d="M158 80V62h24v18z" fill="#ffd166"/>'''

def frise():
    x = lambda a: 40 + (a-1050)/(1550-1050)*560
    pts = [(1096, "On enseigne", "à Oxford", 1), (1325, "Fondation de", "Tenochtitlan", 0), (1428, "Alliance aztèque", "", 1), (1521, "Chute de", "Tenochtitlan", 0)]
    s = f'<path d="M40 160H610" stroke="{P}" stroke-width="5"/><path d="M{x(1428):.0f} 160H{x(1521):.0f}" stroke="#e2711d" stroke-width="16"/>'
    for a, l1, l2, haut in pts:
        X = x(a); anc = "end" if a == 1521 else "start"; X2 = X+8 if anc == "start" else X+6
        ys = (52, 78, 102) if haut else (222, 248, 272)
        s += f'<path d="M{X:.0f} {"110V160" if haut else "160V200"}" stroke="{P}" stroke-width="3"/><circle cx="{X:.0f}" cy="160" r="9" fill="#c4342d"/><text x="{X2-14 if anc=="start" else X2}" y="{ys[0]}" text-anchor="{anc}" font-weight="700" font-size="24">{a}</text><text x="{X2-14 if anc=="start" else X2}" y="{ys[1]}" text-anchor="{anc}">{l1}</text><text x="{X2-14 if anc=="start" else X2}" y="{ys[2]}" text-anchor="{anc}">{l2}</text>'
    return sch(300, s)
s_wombat = sch(300, f'''<g fill="none" stroke="#c4342d" stroke-width="11"><circle cx="110" cy="130" r="52"/><rect x="268" y="80" width="104" height="100" rx="34"/></g>
<g fill="#e9c46a"><circle cx="110" cy="130" r="42"/><rect x="280" y="92" width="80" height="76" rx="22"/><path d="M490 82h90v90h-90z"/></g><path d="M490 82l20-18h90l-20 18zM580 82l20-18v90l-20 18z" fill="#c39a3c"/>
<g stroke="{P}" stroke-width="4" fill="none"><path d="M185 130h52M225 120l12 10-12 10M396 130h66M450 120l12 10-12 10"/></g>
<g text-anchor="middle"><text x="110" y="228">Matière molle,</text><text x="110" y="254">intestin rond</text><text x="320" y="228">La paroi se contracte</text><text x="320" y="254">à deux vitesses</text><text x="540" y="228">Cube d’environ</text><text x="540" y="254">2 cm de côté</text></g>''')
s_emeu = sch(230, '<text x="30" y="40" font-weight="700">Ce que le major a compté</text>' + "".join(f'<rect x="{30+i*34}" y="66" width="15" height="46" rx="7" fill="#e2711d"/>' for i in range(10)) + f'<text x="390" y="97" font-size="30" font-weight="700">= 1 émeu</text><text x="30" y="160">9 860 balles pour 986 émeus revendiqués,</text><text x="30" y="188">sur environ 20 000 oiseaux présents.</text>')
s_cartes = sch(250, f'<g font-size="19"><text x="30" y="40" font-weight="700">Nombre de zéros après le premier chiffre</text><text x="30" y="84">Secondes depuis le Big Bang</text><rect x="30" y="94" width="145" height="26" fill="#0b8790"/><text x="188" y="114" font-weight="700">17 zéros</text><text x="30" y="166">Ordres possibles d’un jeu de 52 cartes</text><rect x="30" y="176" width="570" height="26" fill="#2a4fc9"/><text x="590" y="196" fill="#fff" text-anchor="end" font-weight="700">67 zéros</text></g>')
oui = [3, 4, 5, 6, 8, 17]; non = [7, 9, 11]
def rangée(l, y, c): return "".join(f'<polygon points="{poly(n, 70+i*98, y, 34)}" fill="{c}" fill-opacity=".2" stroke="{c}" stroke-width="4"/><text x="{70+i*98}" y="{y+62}" text-anchor="middle" font-weight="700">{n}</text>' for i, n in enumerate(l))
s_gone = sch(320, f'<text x="30" y="34" font-weight="700">Possibles à la règle et au compas</text>{rangée(oui, 86, "#2a4fc9")}<text x="30" y="196" font-weight="700">Impossibles</text>{rangée(non, 246, "#c4342d")}')
s_venus = sch(230, f'<text x="30" y="50">Un tour sur elle-même</text><rect x="30" y="62" width="500" height="34" fill="#4a2f9e"/><text x="542" y="86" font-weight="700">243 jours</text><text x="30" y="142">Un tour du Soleil</text><rect x="30" y="154" width="463" height="34" fill="#e2711d"/><text x="505" y="178" font-weight="700">225 jours</text>')

def f(id, titre, theme, origine, resume, texte, liens, timbre, svg, legende, wow, nul, jour):
    return dict(id=id, titre=titre, theme=theme, origine=origine, resume=resume, texte=texte.strip(), liens=[dict(titre=a, url=b) for a, b in liens],
                timbre=timbre, visuels=[dict(svg=svg, legende=legende)], wow=wow, nul=nul, exemple=True, cree=1798000000000 + jour*3600000)

E = [
f("oxford-azteques", "L’université d’Oxford est plus vieille que l’Empire aztèque", "Histoire", "Lu",
 "On suivait déjà des cours à Oxford plus de deux siècles avant la fondation de Tenochtitlan.", """
On range souvent les Aztèques avec les civilisations très anciennes, et Oxford avec l’Europe moderne. Les dates disent l’inverse.

Un enseignement existe à Oxford dès 1096. Tenochtitlan, la future capitale aztèque, est fondée en 1325, soit 229 ans plus tard. L’empire lui-même naît d’une alliance entre trois cités en 1428, et sa capitale tombe en 1521.

## Pourquoi ça surprend

On classe les civilisations par ambiance plutôt que par date. Les pyramides évoquent l’Antiquité, même quand elles ont été bâties alors que l’Europe construisait déjà des cathédrales.""",
 [("Smithsonian Magazine", "https://www.smithsonianmag.com/smart-news/oxford-university-is-older-than-the-aztecs-1529607/")], t("#c4342d", oxford), frise(), "En orange, la durée de l’Empire aztèque.", 8, 7, 1),
f("guerre-emeus", "En 1932, l’Australie a envoyé l’armée contre des émeus, et l’a perdue", "Humanité", "Vu sur un site",
 "Deux mitrailleuses, 10 000 cartouches, et des oiseaux qui sont restés.", """
À la fin de 1932, environ 20 000 émeus envahissent des terres agricoles d’Australie-Occidentale. Les fermiers demandent de l’aide, et le gouvernement envoie le major Meredith, deux soldats, deux mitrailleuses Lewis et 10 000 cartouches.

Les tirs commencent le 2 novembre. Dès le 8, la presse se moque et le ministre rappelle les troupes. Elles repartent le 13, puis l’opération s’arrête pour de bon le 10 décembre.

## Le bilan

Le major revendique 986 émeus abattus pour 9 860 balles, exactement dix par oiseau. Ce chiffre un peu trop rond est contesté par les historiens. La population d’émeus, elle, n’a presque pas bougé, et les demandes suivantes d’intervention militaire ont été refusées.""",
 [("L’histoire complète sur Wikipédia (en anglais)", "https://en.wikipedia.org/wiki/Emu_War")], t("#e2711d", emeu), s_emeu, "Dix balles par oiseau, selon le rapport du major.", 9, 10, 2),
f("jeu-52-cartes", "Un jeu de cartes bien mélangé n’a sans doute jamais existé dans cet ordre", "Mathématiques", "Vu en vidéo",
 "Il y a plus de façons de ranger 52 cartes que d’atomes sur Terre.", """
Pour la première carte, il y a 52 choix. Pour la deuxième, 51. Puis 50, et ainsi de suite. On multiplie le tout, et on obtient ce que les mathématiciens notent 52! (factorielle 52) : environ 8 suivi de 67 zéros.

C’est plus que le nombre estimé d’atomes sur Terre. Même en essayant un ordre par seconde depuis le Big Bang, on n’aurait exploré qu’une part ridicule des possibilités.

## La conséquence

Si tu mélanges vraiment bien un jeu, l’ordre que tu tiens en main n’est très probablement jamais apparu dans l’histoire. Et il ne reviendra sans doute jamais.""",
 [("52 factorial, la vidéo", "https://www.youtube.com/watch?v=mj65xvkeftE"), ("L’explication de l’université McGill", "https://mcgill.ca/oss/node/7151")], t("#2a4fc9", cartes), s_cartes, "Chaque zéro de plus multiplie le nombre par dix.", 10, 8, 3),
f("polygone-17", "On peut tracer un polygone à 17 côtés à la règle et au compas, mais pas à 7", "Mathématiques", "Lu",
 "Gauss l’a démontré en 1796, à 18 ans.", """
Avec une règle sans graduation et un compas, on trace facilement un triangle, un carré ou un hexagone réguliers. Les Grecs savaient aussi faire le pentagone. Mais personne n’arrivait à faire celui à 7 côtés.

En 1796, le jeune Gauss montre que le polygone régulier à 17 côtés est possible. Personne ne s’y attendait.

## La règle cachée

Le nombre de côtés doit être une puissance de 2, multipliée éventuellement par des « nombres premiers de Fermat » tous différents. On n’en connaît que cinq : 3, 5, 17, 257 et 65 537. Comme 7 n’en fait pas partie, l’heptagone régulier est impossible, pour toujours.""",
 [("Les polygones constructibles sur Wikipédia", "https://fr.wikipedia.org/wiki/Th%C3%A9or%C3%A8me_de_Gauss-Wantzel")], t("#2a4fc9", gone), s_gone, "Quelques polygones réguliers, selon leur nombre de côtés.", 8, 9, 4),
f("wombat-cubes", "Le wombat fait des crottes en forme de cube", "Animaux", "Entendu",
 "Jusqu’à cent petits cubes par jour, sortis d’un intestin pourtant rond.", """
Le wombat est un marsupial australien trapu, et le seul animal connu à produire des crottes cubiques. Elles font environ deux centimètres, et il peut en déposer jusqu’à cent par jour.

## Comment ça marche

Son intestin mesure environ dix mètres. Certaines parties de la paroi sont rigides, d’autres souples, et elles ne se contractent pas à la même vitesse. Au fil d’environ 40 000 contractions, les angles se forment peu à peu.

## À quoi ça sert

Le wombat marque son territoire sur des pierres et des troncs. L’hypothèse la plus courante : un cube roule moins qu’une boule. L’équipe qui a étudié la question espère aussi en tirer de nouvelles façons de mouler des objets.""",
 [("L’explication du Smithsonian", "https://www.smithsonianmag.com/smart-news/scientists-have-solved-mystery-how-wombats-poop-cubes-180976898/"), ("L’étude scientifique dans Soft Matter", "https://pubs.rsc.org/en/content/articlehtml/2021/sm/d0sm01230k")], t("#2f8a4e", wombat), s_wombat, "Du rond au cube, vu en coupe et simplifié.", 9, 10, 5),
f("jour-venus", "Sur Vénus, un jour dure plus longtemps qu’une année", "Espace", "Vu sur un site",
 "La planète met 243 jours à tourner sur elle-même, et 225 à faire le tour du Soleil.", """
Vénus tourne si lentement qu’elle boucle son tour du Soleil avant d’avoir fini un tour sur elle-même : 225 jours terrestres contre 243.

Elle tourne aussi à l’envers par rapport à la Terre. Le Soleil s’y lève donc à l’ouest et se couche à l’est.

## Le piège à connaître

Comme elle tourne à l’envers tout en avançant, le Soleil revient au même endroit du ciel au bout d’environ 117 jours terrestres. Un jour au sens « d’un lever de Soleil à l’autre » reste donc plus court que l’année. Tout dépend de ce qu’on appelle un jour.""",
 [("Vénus vue par la NASA", "https://science.nasa.gov/venus/venus-facts/")], t("#4a2f9e", venus), s_venus, "Durées en jours terrestres.", 9, 8, 6),
]
(R/"exemples.json").write_text(json.dumps(E, ensure_ascii=False, indent=1), "utf-8")
h = (R/"index.html").read_text("utf-8"); m = '<script id="exemples" type="application/json">[]</script>'
assert h.count(m) == 1
(R/"apercu").mkdir(exist_ok=True)
(R/"apercu/incroyable-et-inutile.html").write_text(h.replace(m, m.replace("[]", json.dumps(E, ensure_ascii=False).replace("<", "\\u003c"))), "utf-8")
