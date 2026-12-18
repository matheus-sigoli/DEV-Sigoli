import { defineConfig } from "astro/config";

// Na Vercel, o domínio de produção vem do ambiente; SITE_URL permite forçar um domínio próprio.
const dominio = process.env.VERCEL_PROJECT_PRODUCTION_URL;
const site = process.env.SITE_URL ?? (dominio ? `https://${dominio}` : "http://localhost:4321");

export default defineConfig({
  site,
  // Nada de CSS ou JS embutido no HTML: é o que permite uma CSP sem 'unsafe-inline'.
  build: { inlineStylesheets: "never" },
  vite: { build: { assetsInlineLimit: 0 } },
  devToolbar: { enabled: false },
});
