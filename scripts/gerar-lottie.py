"""Gera public/lottie/nasce-um-site.json: conversa -> desenho -> código -> no ar.
Cada passo ocupa 75 quadros (30 fps). Rode com: npm run lottie"""
import json, pathlib

W, H, FPS, OP = 800, 600, 30, 300
cor = lambda h: [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)] + [1]
TINTA, BRANCO, CINZA = cor("#101114"), cor("#ffffff"), cor("#c5c8ce")
VERDE, AMARELO, CEU = cor("#3dff7a"), cor("#ffeb00"), cor("#8fd3fe")
S = {"o": {"x": [.2], "y": [0]}, "i": {"x": [.15], "y": [1]}}   # chegada com freio longo

def fixo(v): return {"a": 0, "k": v}
def anim(*qs):
    """qs = (quadro, valor)..."""
    ks = []
    for n, (t, v) in enumerate(qs):
        k = {"t": t, "s": v if isinstance(v, list) else [v]}
        if n < len(qs) - 1:
            d = len(k["s"])
            k["o"] = {"x": [.3] * d, "y": [0] * d}; k["i"] = {"x": [.15] * d, "y": [1] * d}
        ks.append(k)
    return {"a": 1, "k": ks}
def ret(w, h, r): return {"ty": "rc", "d": 1, "p": fixo([0, 0]), "s": fixo([w, h]), "r": fixo(r)}
def elip(d, p=(0, 0)): return {"ty": "el", "d": 1, "p": fixo(list(p)), "s": fixo([d, d])}
def pinta(c): return {"ty": "fl", "c": c if isinstance(c, dict) else fixo(c), "o": fixo(100), "r": 1}
def traco(c, w): return {"ty": "st", "c": fixo(c), "o": fixo(100), "w": fixo(w), "lc": 2, "lj": 2}
def grupo(*it): return {"ty": "gr", "it": [*it, {"ty": "tr", "p": fixo([0, 0]), "a": fixo([0, 0]), "s": fixo([100, 100]), "r": fixo(0), "o": fixo(100)}]}

camadas = []
def camada(nome, formas, p, s=None, o=None, a=(0, 0), ip=0):
    camadas.append({"ddd": 0, "ind": len(camadas) + 1, "ty": 4, "nm": nome, "sr": 1, "ao": 0, "bm": 0,
        "ip": ip, "op": OP + 1, "st": 0, "shapes": formas,
        "ks": {"o": o or fixo(100), "r": fixo(0), "p": p if isinstance(p, dict) else fixo([*p, 0]),
               "a": fixo([*a, 0]), "s": s or fixo([100, 100, 100])}})
def cresce(t, fim=None):
    q = [(t, [0, 0, 100]), (t + 16, [100, 100, 100])]
    if fim: q += [(fim, [100, 100, 100]), (fim + 12, [0, 0, 100])]
    return anim(*q)

# ---- passo 4: cursor, clique e endereço (por cima de tudo)
seta = {"ty": "sh", "d": 1, "ks": fixo({"c": True,
    "v": [[0, 0], [0, 46], [12, 35], [20, 54], [30, 50], [22, 31], [38, 31]],
    "i": [[0, 0]] * 7, "o": [[0, 0]] * 7})}
camada("cursor", [grupo(seta, traco(BRANCO, 5), pinta(TINTA))],
       anim((236, [720, 640, 0]), (258, [226, 394, 0])), ip=225,
       s=anim((258, [100, 100, 100]), (262, [86, 86, 100]), (268, [100, 100, 100])))
camada("onda", [grupo(elip(60), traco(TINTA, 4))], (226, 394), ip=262,
       s=anim((262, [20, 20, 100]), (284, [210, 210, 100])), o=anim((262, 90), (284, 0)))
camada("no-ar", [grupo(elip(20), pinta(VERDE))], (604, 125), s=cresce(268), ip=225)
camada("endereco", [grupo(ret(250, 14, 7), pinta(TINTA))], (196, 125), a=(-125, 0),
       s=anim((228, [0, 100, 100]), (248, [100, 100, 100])), ip=225)
camada("barra", [grupo(ret(460, 34, 17), pinta(BRANCO))], (400, 125), s=anim((225, [0, 100, 100]), (240, [100, 100, 100])), ip=225)

# ---- passos 2 e 3: blocos da página; contorno no desenho, cor no código
def bloco(nome, x, y, w, h, r, c, t2, t3):
    camada(nome + "-cor", [grupo(ret(w, h, r), pinta(c))], (x - w / 2, y), a=(-w / 2, 0),
           s=anim((t3, [0, 100, 100]), (t3 + 18, [100, 100, 100])), ip=150)
    camada(nome + "-traco", [grupo(ret(w, h, r), traco(TINTA, 3))], (x, y), s=cresce(t2),
           o=anim((t3 + 4, 100), (t3 + 16, 0)), ip=75)
bloco("titulo",  284, 236, 248, 34, 6, TINTA, 98, 152)
bloco("titulo2", 246, 284, 172, 34, 6, TINTA, 102, 156)
bloco("texto",   270, 330, 220, 12, 6, CINZA, 106, 160)
bloco("botao",   226, 388, 132, 44, 10, VERDE, 110, 166)
bloco("imagem",  532, 310, 176, 204, 12, CEU, 114, 172)
bloco("faixa",   400, 476, 480, 64, 12, AMARELO, 118, 180)
camada("barra-traco", [grupo(ret(460, 34, 17), traco(TINTA, 3))], (400, 125), s=cresce(94), ip=75)
camada("janela", [grupo(ret(560, 450, 22), traco(TINTA, 6), pinta(BRANCO))], (400, 310), s=cresce(80), ip=75)

# ---- passo 1: conversa
for n, x in enumerate((470, 500, 530)):
    b = 44 + n * 4
    camada(f"digitando{n}", [grupo(elip(16), pinta(TINTA))],
           anim((b, [x, 372, 0]), (b + 7, [x, 358, 0]), (b + 14, [x, 372, 0])), s=cresce(38 + n * 2, 72))
camada("balao-resposta", [grupo(ret(190, 84, 30), pinta(VERDE))], (500, 372), s=cresce(32, 74))
for n, (w, y) in enumerate(((230, 216), (170, 246))):
    camada(f"linha{n}", [grupo(ret(w, 12, 6), pinta(BRANCO))], (200, y), a=(-w / 2, 0),
           s=anim((14 + n * 4, [0, 100, 100]), (28 + n * 4, [100, 100, 100]), (72, [100, 100, 100]), (80, [0, 100, 100])))
camada("balao-pedido", [grupo(ret(310, 110, 34), pinta(TINTA))], (318, 231), s=cresce(2, 74))

doc = {"v": "5.12.2", "fr": FPS, "ip": 0, "op": OP, "w": W, "h": H, "nm": "Nasce um site", "ddd": 0, "assets": [], "layers": camadas,
       "markers": [{"cm": n, "tm": i * 75, "dr": 75} for i, n in enumerate(("conversa", "desenho", "codigo", "no-ar"))]}
destino = pathlib.Path(__file__).parent.parent / "public/lottie/nasce-um-site.json"
destino.write_text(json.dumps(doc, separators=(",", ":")))
print(destino, destino.stat().st_size, "bytes")
