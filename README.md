# DEV.SIGOLI

Portfólio de **Matheus Sigoli**: sites, lojas online, sistemas e mapas de dados.

## Rodar

```bash
npm install
npm run dev       # http://localhost:4321
npm run build     # gera dist/
```

Precisa do Node.js 22.12 ou mais novo. A cada `git push` na `main`, a Vercel publica.

## Onde editar

| O quê | Arquivo |
|---|---|
| Projetos (textos, links, avisos, ordem) | `src/data/projetos.ts` |
| WhatsApp, Instagram, LinkedIn, GitHub | `src/data/contato.ts` |
| Serviços, etapas e "Quem faz" | `src/pages/index.astro` |
| Cores de cada projeto | alto de `src/styles/projetos.css` |
| Detalhe de cada projeto | `src/components/Detalhe.astro` |
| Telas dos projetos | `src/assets/projetos/` |
| Animação Lottie | `scripts/gerar-lottie.py`, depois `npm run lottie` |

Com domínio próprio, crie na Vercel a variável `SITE_URL` (ex.: `https://devsigoli.com.br`).

## Testes

```bash
pip install playwright && playwright install chromium
npm run build && npm run testar
```

Abre o site em cinco tamanhos de tela com os cabeçalhos de segurança de produção e confere rolagem, imagens, contraste, alvos de toque, links, menu, pedido e movimento reduzido.

## Documentos

[CONTEXT.md](CONTEXT.md), [DESIGN.md](DESIGN.md), [PRODUCT.md](PRODUCT.md), [SECURITY.md](SECURITY.md) e [decisões](docs/adr).

As marcas, telas e conteúdos dos projetos mostrados pertencem aos seus donos.
