const semMovimento = matchMedia("(prefers-reduced-motion: reduce)");

/* Faixas da abertura: uma sempre aberta; passar o mouse ou focar troca. */
const faixas = [...document.querySelectorAll<HTMLElement>(".faixa")];
const abrir = (f: HTMLElement) => faixas.forEach((x) => x.classList.toggle("aberta", x === f));
for (const f of faixas) {
  f.addEventListener("pointerenter", (e) => e.pointerType === "mouse" && abrir(f));
  f.addEventListener("focusin", () => abrir(f));
}

/* O ponto da marca assume a cor do projeto que está na tela. */
const topo = document.querySelector<HTMLElement>(".topo")!;
const paineis = document.querySelectorAll<HTMLElement>(".projeto");
const visiveis = new Set<Element>();
const observador = new IntersectionObserver(
  (entradas) => {
    for (const e of entradas) e.isIntersecting ? visiveis.add(e.target) : visiveis.delete(e.target);
    const atual = [...visiveis].pop() as HTMLElement | undefined;
    topo.dataset.projeto = atual?.dataset.projeto ?? "";
  },
  { rootMargin: "-45% 0px -50% 0px" },
);
paineis.forEach((p) => observador.observe(p));

/* Menu do celular: fecha ao escolher, ao tocar fora e com Esc. */
const menu = document.querySelector<HTMLDetailsElement>(".menu")!;
document.addEventListener("click", (e) => {
  const alvo = e.target as Element;
  if (!menu.contains(alvo) || alvo.closest("a")) menu.open = false;
});
document.addEventListener("keydown", (e) => {
  if (e.key !== "Escape" || !menu.open) return;
  menu.open = false;
  menu.querySelector("summary")!.focus();
});

/* Pedido: monta a mensagem e abre o WhatsApp. Nada é enviado nem salvo pelo site. */
const form = document.querySelector<HTMLFormElement>("#pedido")!;
form.addEventListener("submit", (e) => {
  e.preventDefault();
  const d = new FormData(form);
  const campo = (n: string) => String(d.get(n) ?? "").trim();
  const linhas = [
    `Olá, Matheus!${campo("nome") ? ` Aqui é ${campo("nome")}.` : ""} Vim pelo seu portfólio.`,
    "",
    `*Preciso de:* ${campo("tipo")}`,
  ];
  if (campo("text")) linhas.push(`*Sobre o projeto:* ${campo("text")}`);
  const url = `https://wa.me/${form.dataset.whatsapp}?text=${encodeURIComponent(linhas.join("\n"))}`;
  window.open(url, "_blank", "noopener");
});
document.querySelectorAll<HTMLElement>("[data-servico]").forEach((a) =>
  a.addEventListener("click", () => {
    const r = form.querySelector<HTMLInputElement>(`input[value="${CSS.escape(a.dataset.servico!)}"]`);
    if (r) r.checked = true;
  }),
);

/* Cena Lottie: toca uma vez ao aparecer e para na página pronta. Cada passo mostra o seu trecho. */
const cena = document.querySelector<HTMLElement>("#cena")!;
const botoes = [...document.querySelectorAll<HTMLButtonElement>("[data-passo]")];
const FIM = [74, 149, 224, 299];
const marcar = (n: number) =>
  botoes.forEach((b, i) => {
    b.setAttribute("aria-pressed", String(i === n));
    b.closest("li")!.classList.toggle("atual", i === n);
  });

const preparar = async () => {
  const [{ default: lottie }, dados] = await Promise.all([
    import("lottie-web/build/player/lottie_light"),
    fetch("/lottie/nasce-um-site.json").then((r) => r.json()),
  ]);
  const anim = lottie.loadAnimation({
    container: cena, renderer: "svg", loop: false, autoplay: false, animationData: dados,
    rendererSettings: { preserveAspectRatio: "xMidYMid meet" },
  });
  let seguir = true;
  anim.addEventListener("enterFrame", () => {
    if (seguir) marcar(Math.min(3, Math.floor((anim.currentFrame + anim.firstFrame) / 75)));
  });
  botoes.forEach((b, i) =>
    b.addEventListener("click", () => {
      seguir = false;
      marcar(i);
      anim.resetSegments(true);
      if (semMovimento.matches) anim.goToAndStop(FIM[i], true);
      else anim.playSegments([i * 75, FIM[i]], true);
    }),
  );
  if (semMovimento.matches) {
    seguir = false;
    anim.goToAndStop(FIM[3], true);
  } else {
    anim.playSegments([0, FIM[3]], true);
  }
};
new IntersectionObserver((es, o) => {
  if (es.some((e) => e.isIntersecting)) {
    o.disconnect();
    preparar().catch(() => cena.classList.add("sem-cena"));
  }
}, { threshold: 0.35 }).observe(cena);
