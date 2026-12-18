# 0003: Avisar quando um projeto está em pausa
**Decisão:** cada projeto pode ter um `aviso`, e o botão "Abrir o site" some quando não há `site`.
**Motivo:** em 17/12/2026 os bancos de minhaCPA, MyGrana e LOFS estavam pausados no Supabase. Um aviso claro é melhor que levar a pessoa a uma tela de erro.
**Como desfazer:** reative o banco e apague a linha `aviso` em `src/data/projetos.ts`. Na LOFS, inclua também `site: "https://lofs-osasco.vercel.app"`.
