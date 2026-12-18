"""Testes de navegador do site já construído (rode `npm run build` antes).
Serve dist/ com os MESMOS cabeçalhos do vercel.json, para a CSP ser testada de verdade.
Uso: pip install playwright && playwright install chromium && npm run testar"""
import functools, http.server, json, pathlib, re, sys, threading, urllib.parse
from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).parent.parent
SAIDA = RAIZ / "testes-saida"; SAIDA.mkdir(exist_ok=True)
REGRAS = json.loads((RAIZ / "vercel.json").read_text())["headers"]

class Servidor(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        for r in REGRAS:
            if re.fullmatch(r["source"], self.path.split("?")[0]):
                for h in r["headers"]:
                    # sem https no teste local
                    self.send_header(h["key"], h["value"].replace("; upgrade-insecure-requests", ""))
        super().end_headers()
    def log_message(self, *a): pass

srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Servidor, directory=str(RAIZ / "dist")))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{srv.server_port}/"
falhas = []
def confere(nome, ok, extra=""):
    print(("ok    " if ok else "FALHA ") + nome + (f" ({extra})" if extra and not ok else ""))
    if not ok: falhas.append(nome)

CONTRASTE = """() => {
  const c = document.createElement('canvas').getContext('2d', {willReadFrequently: true});
  const rgb = s => { c.clearRect(0,0,1,1); c.fillStyle = s; c.fillRect(0,0,1,1); return [...c.getImageData(0,0,1,1).data]; };
  const lum = ([r,g,b]) => { const f = v => (v/=255) <= .03928 ? v/12.92 : ((v+.055)/1.055)**2.4; return .2126*f(r)+.7152*f(g)+.0722*f(b); };
  const ruins = [];
  for (const e of document.querySelectorAll('main *, header *, footer *')) {
    if (![...e.childNodes].some(n => n.nodeType === 3 && n.data.trim()) || e.closest('svg,.so-leitor,[aria-hidden]')) continue;
    if (!e.getClientRects().length) continue;
    const s = getComputedStyle(e); let p = e, fundo;
    while (p && !fundo) { const b = rgb(getComputedStyle(p).backgroundColor); if (b[3] === 255) fundo = b; p = p.parentElement; }
    fundo ??= [255,255,255];
    const [a, b] = [lum(rgb(s.color)), lum(fundo)].sort((x, y) => y - x), r = (a+.05)/(b+.05);
    const t = parseFloat(s.fontSize), grande = t >= 24 || (t >= 18.66 && +s.fontWeight >= 700);
    if (r < (grande ? 3 : 4.5)) ruins.push(e.textContent.trim().slice(0, 30) + ' ' + r.toFixed(2));
  }
  return ruins; }"""

with sync_playwright() as pw:
    nav = pw.chromium.launch()
    for nome, largura, altura in (("desktop", 1440, 900), ("notebook", 1024, 700), ("tablet", 820, 1100), ("celular", 390, 844), ("pequeno", 320, 640)):
        ctx = nav.new_context(viewport={"width": largura, "height": altura}, is_mobile=largura < 600, has_touch=largura < 600)
        pg = ctx.new_page(); erros = []
        pg.on("console", lambda m: erros.append(m.text) if m.type in ("error", "warning") else None)
        pg.on("pageerror", lambda e: erros.append(str(e)))
        pg.on("response", lambda r: erros.append(f"{r.status} {r.url}") if r.status >= 400 else None)
        pg.goto(URL, wait_until="networkidle")
        pg.screenshot(path=SAIDA / f"{nome}-abertura.png")
        for y in range(0, pg.evaluate("document.body.scrollHeight"), altura // 2):
            pg.evaluate("y => scrollTo({top: y, behavior: 'instant'})", y); pg.wait_for_timeout(60)
        pg.evaluate("document.querySelector('#cena').scrollIntoView({block: 'center', behavior: 'instant'})")
        pg.wait_for_selector("#cena svg"); pg.wait_for_timeout(11000 if nome == "desktop" else 500)
        confere(f"{nome}: sem rolagem lateral", pg.evaluate("document.documentElement.scrollWidth <= innerWidth"))
        confere(f"{nome}: imagens carregadas", pg.evaluate("[...document.images].filter(i => i.getClientRects().length).every(i => i.complete && i.naturalWidth > 0)"))
        fora = pg.evaluate("[...document.querySelectorAll('h1,h2,h3,p,li,dd,a.botao,figure')].filter(e => { const r = e.getBoundingClientRect(); return r.width && !e.closest('.faixas,.pular,.so-leitor') && (r.right > innerWidth + 1 || r.left < -1 || e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).display !== 'inline') }).map(e => e.tagName + ' ' + e.textContent.trim().slice(0, 30))")
        confere(f"{nome}: textos cabem", not fora, str(fora[:5]))
        if nome in ("desktop", "celular"):
            c = pg.evaluate(CONTRASTE); confere(f"{nome}: contraste AA", not c, str(c[:8]))
        pequenos = pg.evaluate("[...document.querySelectorAll('button,.botao,.servico-pedir,.redes a,.faixa a,.opcoes span')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.height < 43.5 }).map(e => e.textContent.trim().slice(0, 25))")
        confere(f"{nome}: alvos de toque de 44px", not pequenos, str(pequenos[:5]))
        confere(f"{nome}: console limpo, CSP respeitada", not erros, str(erros[:4]))
        pg.screenshot(path=SAIDA / f"{nome}-inteira.png", full_page=True)
        ctx.close()

    ctx = nav.new_context(viewport={"width": 1440, "height": 900}); pg = ctx.new_page(); pg.goto(URL, wait_until="networkidle")
    pg.hover(".faixa.p-stadium"); pg.wait_for_timeout(900)
    confere("faixa abre com o mouse", "aberta" in pg.get_attribute(".faixa.p-stadium", "class"))
    pg.screenshot(path=SAIDA / "faixa-stadium.png")
    pg.click(".faixa.p-stadium a"); pg.wait_for_timeout(1500)
    confere("clique na faixa leva ao projeto", abs(pg.evaluate("document.querySelector('#stadium').getBoundingClientRect().top") - 68) < 4)
    pg.mouse.wheel(0, 500); pg.wait_for_timeout(600)
    confere("ponto da marca troca de cor", pg.get_attribute(".topo", "data-projeto") == "stadium")
    quebradas = pg.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].map(a => a.getAttribute('href')).filter(h => !document.querySelector(h))")
    confere("âncoras existem", not quebradas, str(quebradas))
    inseguros = pg.evaluate("[...document.querySelectorAll('a[target=_blank]')].filter(a => !a.rel.includes('noopener') || !a.href.startsWith('https://')).length")
    confere("links externos em https com noopener", inseguros == 0)
    pg.click("[data-servico='Loja online']"); pg.wait_for_timeout(1200)
    confere("serviço já vem marcado no pedido", pg.is_checked("input[value='Loja online']"))
    pg.evaluate("window.open = u => { window.__aberto = u }")
    texto = 'Loja & cia <script>alert(1)</script> "50%" #1'
    pg.fill("[name=nome]", "Ana"); pg.fill("[name=text]", texto); pg.click("#pedido button")
    u = urllib.parse.urlsplit(pg.evaluate("window.__aberto")); msg = urllib.parse.parse_qs(u.query)["text"][0]
    confere("pedido abre o WhatsApp certo", u.netloc == "wa.me" and u.path == "/5511941586970")
    confere("mensagem chega inteira e escapada", texto in msg and "Aqui é Ana." in msg and "Loja online" in msg, msg)
    confere("nada fica salvo no navegador", pg.evaluate("localStorage.length + sessionStorage.length") == 0 and not ctx.cookies())
    pg.evaluate("document.querySelector('#cena').scrollIntoView({block: 'center', behavior: 'instant'})"); pg.wait_for_selector("#cena svg")
    for i, n in enumerate(("conversa", "desenho", "codigo", "no-ar")):
        pg.click(f"[data-passo='{i}']"); pg.wait_for_timeout(2900 if i else 1500)
        pg.locator("#cena").screenshot(path=SAIDA / f"cena-{i}-{n}.png")
        confere(f"passo {n} responde", pg.get_attribute(f"[data-passo='{i}']", "aria-pressed") == "true")
    ctx.close()

    ctx = nav.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True); pg = ctx.new_page(); pg.goto(URL, wait_until="networkidle")
    pg.tap(".menu summary"); pg.screenshot(path=SAIDA / "menu.png"); confere("menu do celular abre", pg.is_visible(".menu a[href='#sobre']"))
    pg.tap(".menu a[href='#sobre']"); pg.wait_for_timeout(1800)
    confere("menu fecha e leva à seção", not pg.is_visible(".menu a[href='#sobre']") and abs(pg.evaluate("document.querySelector('#sobre').getBoundingClientRect().top") - 68) < 6)
    ctx.close()

    ctx = nav.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce"); pg = ctx.new_page(); pg.goto(URL)
    pg.evaluate("document.querySelector('#cena').scrollIntoView({block: 'center'})"); pg.wait_for_selector("#cena svg"); pg.wait_for_timeout(400)
    a = pg.inner_html("#cena"); pg.wait_for_timeout(900)
    confere("movimento reduzido: cena parada", a == pg.inner_html("#cena"))
    ctx.close()
    ctx = nav.new_context(java_script_enabled=False, viewport={"width": 390, "height": 844}); pg = ctx.new_page(); pg.goto(URL)
    confere("sem JavaScript: projetos e contato visíveis", pg.is_visible("#grana .projeto-nome") and pg.is_visible(".redes"))
    ctx.close(); nav.close()
print(f"\n{len(falhas)} falha(s)"); sys.exit(bool(falhas))
