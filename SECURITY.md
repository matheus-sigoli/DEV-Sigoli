# Segurança

Revisão focada feita em 17/12/2026, antes da primeira publicação. Nenhuma falha confirmada.

| Área | Situação |
|---|---|
| Superfície | Site estático: sem servidor, banco, login, API ou variável secreta |
| Entrada do usuário | O formulário vira texto com `encodeURIComponent` em um link para `wa.me`. Nada é escrito no HTML, enviado ao site ou salvo |
| Injeção de código | CSP sem `unsafe-inline`, só arquivos do próprio site. O único `set:html` é o JSON-LD, com dados fixos e `<` escapado |
| Terceiros | Nenhum script, fonte, pixel ou cookie externo |
| Clickjacking | `frame-ancestors 'none'` e `X-Frame-Options: DENY` |
| Links externos | HTTPS e `noopener` em todos (conferido nos testes) |
| Dependências | `npm audit` sem alertas. `css-what` foi fixado em versão corrigida por `overrides`; era usado só na geração do site |
| Segredos e metadados | Sem chaves no repositório e sem EXIF nas imagens |

**Dados pessoais públicos por escolha do dono:** nome, foto, cidade, WhatsApp, Instagram, LinkedIn e GitHub.

Os cabeçalhos ficam em `vercel.json`, e `npm run testar` usa os mesmos cabeçalhos. Esta revisão cobre só este repositório, não os projetos mostrados nele.

Achou um problema? Fale com [@matheus-sigoli](https://github.com/matheus-sigoli).
