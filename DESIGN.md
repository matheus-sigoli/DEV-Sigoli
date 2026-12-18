# DEV.SIGOLI: design

**Ideia central:** a página é branca e quieta; quem traz cor são os projetos. Cada um ocupa um painel com a cor, a letra e um detalhe do próprio site.

- **O ponto** da marca (DEV•SIGOLI) assume a cor do projeto que está na tela.
- **As nove faixas** da abertura são o índice. No computador, uma fica aberta mostrando o site; no celular, viram uma lista.
- **Letra base:** Schibsted Grotesk. Os nomes dos projetos usam a fonte de cada site, em subconjuntos de 1 a 4 KB (`public/fontes`), só com as letras do nome.
- **Cores:** papel `#ffffff`, tinta `#101114`, destaque `#3dff7a`. As paletas dos projetos ficam no alto de `src/styles/projetos.css`.
- **Movimento:** só quando explica algo (o site nascendo, o ponteiro do dial, o carimbo). Nada depende de animação, e `prefers-reduced-motion` desliga tudo.
- **Não usar:** molduras falsas de navegador, sombras decorativas, textos em caixa alta acima dos títulos, cartões dentro de cartões.
