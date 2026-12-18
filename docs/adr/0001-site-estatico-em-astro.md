# 0001: Site estático em Astro
**Decisão:** gerar HTML estático com Astro, sem servidor e sem banco.
**Motivo:** o conteúdo muda pouco, e o site precisa abrir rápido e continuar no ar sozinho. Menos partes, menos manutenção e menos superfície de ataque.
**Consequência:** um conteúdo novo exige um commit; a Vercel publica em seguida.
