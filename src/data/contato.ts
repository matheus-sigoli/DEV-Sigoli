/** Contatos públicos. Altere aqui e o site inteiro acompanha. */
export const contato = {
  nome: "Matheus Sigoli",
  marca: "DEV.SIGOLI",
  cidade: "Osasco, SP",
  whatsapp: "5511941586970",
  whatsappVisivel: "(11) 94158-6970",
  instagram: "https://www.instagram.com/dev.sigoli/",
  instagramVisivel: "@dev.sigoli",
  linkedin: "https://www.linkedin.com/in/matheus-sigoli-rosino/",
  github: "https://github.com/matheus-sigoli",
} as const;

export const linkWhatsapp = (mensagem: string) =>
  `https://wa.me/${contato.whatsapp}?text=${encodeURIComponent(mensagem)}`;
