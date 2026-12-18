import type { ImageMetadata } from "astro";
import ct from "../assets/projetos/ct.webp";
import ctCelular from "../assets/projetos/ct-celular.png";
import umi from "../assets/projetos/umi.webp";
import tse from "../assets/projetos/tse.webp";
import cpa from "../assets/projetos/cpa.webp";
import stadium from "../assets/projetos/stadium-resultados.webp";
import stadiumCapa from "../assets/projetos/stadium.webp";
import stadiumCelular from "../assets/projetos/stadium-celular.png";
import ms from "../assets/projetos/ms.webp";
import joga from "../assets/projetos/joga.webp";
import grana from "../assets/projetos/grana.webp";
import lofs from "../assets/projetos/lofs.png";

export interface Projeto {
  /** Vira a âncora (#id), a classe de cores em projetos.css e o arquivo da fonte. */
  id: "ct" | "umi" | "tse" | "cpa" | "stadium" | "ms" | "joga" | "lofs" | "grana";
  nome: string;
  tipo: "cliente" | "proprio";
  resumo: string;
  descricao: string;
  feito: string[];
  tecnologias: string[];
  /** Endereço no ar. Sem `site`, o botão não aparece. */
  site?: string;
  codigo: string;
  /** Aviso honesto ao visitante. Apague a linha quando deixar de valer. */
  aviso?: string;
  credito?: string;
  layout: "amplo" | "lado" | "invertido" | "marca";
  tela: ImageMetadata;
  telaAlt: string;
  /** Imagem da faixa na abertura, quando for diferente da principal. */
  capa?: ImageMetadata;
  celular?: ImageMetadata;
}

export const projetos: Projeto[] = [
  {
    id: "ct",
    nome: "CT Design",
    tipo: "cliente",
    resumo: "Site de vendas para um estúdio de flyers esportivos.",
    descricao:
      "O Caio Toledo cria artes para times de futebol e fecha tudo pelo WhatsApp. O site mostra as artes, abre os preços e termina sempre no mesmo lugar: uma conversa com o pedido já escrito.",
    feito: [
      "Montador com prévia ao vivo: a pessoa escolhe a arte, digita os times e vê o resultado na hora",
      "Preços e planos em um arquivo só, fácil de atualizar",
      "Seções próprias para os parceiros Barcelapa FC e GG Cup",
    ],
    tecnologias: ["Next.js", "React", "Tailwind CSS", "Lottie", "Vercel"],
    site: "https://ct-design.vercel.app",
    codigo: "https://github.com/matheus-sigoli/CT-Design",
    layout: "amplo",
    tela: ct,
    telaAlt: "Página inicial da CT Design, com o título Seu time no feed, todo jogo e um leque de flyers verdes",
    celular: ctCelular,
  },
  {
    id: "umi",
    nome: "uminternauta",
    tipo: "cliente",
    resumo: "Acervo de jingles e materiais de campanhas eleitorais.",
    descricao:
      "O uminternauta reúne jingles, cartazes e documentos de eleições. Refiz o site do acervo para que dê para explorar por mapa, por ano ou por busca, sem a música parar quando a página muda.",
    feito: [
      "Mapa-múndi navegável, feito com d3-geo",
      "Dial do tempo: gire até um ano e ouça o que tocava naquela campanha",
      "Três idiomas: português, inglês e espanhol",
    ],
    tecnologias: ["Next.js", "React", "TypeScript", "d3-geo", "Vercel"],
    site: "https://sonsdascampanhas.vercel.app",
    codigo: "https://github.com/uminternauta/uminternauta",
    credito: "Acervo do uminternauta. Desenvolvimento do site por mim.",
    layout: "invertido",
    tela: umi,
    telaAlt: "Página inicial do uminternauta, com o título O som das campanhas eleitorais e um mapa com países em destaque",
  },
  {
    id: "tse",
    nome: "Sigoli.TSE",
    tipo: "proprio",
    resumo: "Resultados eleitorais em mapa, do país ao local de votação.",
    descricao:
      "Meu maior projeto. Transforma dados do TSE e de arquivos históricos em mapas que qualquer pessoa consegue ler: clique em um município e veja como ele votou, por zona, bairro e local de votação.",
    feito: [
      "Scripts que baixam, conferem e compactam os dados oficiais",
      "Mapas em SVG desenhados sem biblioteca de mapas",
      "Eleições do Brasil e de outros 13 países, com tema claro e cores para daltonismo",
    ],
    tecnologias: ["Next.js", "TypeScript", "SVG", "TopoJSON", "GitHub Actions", "Cloudflare Workers"],
    site: "https://sigoli-tse.dev-matheussigoli.workers.dev",
    codigo: "https://github.com/matheus-sigoli/Sigoli-TSE",
    layout: "amplo",
    tela: tse,
    telaAlt: "Mapa do estado de São Paulo por município no Sigoli.TSE, com filtros à esquerda e resultados à direita",
  },
  {
    id: "cpa",
    nome: "minhaCPA",
    tipo: "proprio",
    resumo: "Plataforma gratuita de estudo para a certificação CPA.",
    descricao:
      "Aulas, treinos e simulados para a CPA da ANBIMA, organizados pelo programa oficial. O simulado tem o tamanho, o tempo e os pesos da prova de verdade.",
    feito: [
      "19 aulas e 58 questões comentadas, com simulado de 50 questões em 2h30",
      "Conta do aluno com histórico, evolução e acertos por módulo",
      "LGPD na prática: baixar os dados e excluir a conta sem pedir a ninguém",
    ],
    tecnologias: ["Next.js", "Supabase", "PostgreSQL", "Tailwind CSS", "shadcn/ui", "Vercel"],
    site: "https://minhacpa.vercel.app",
    codigo: "https://github.com/matheus-sigoli/minhaCPA",
    aviso: "Login e cadastro em pausa no momento. A página inicial está aberta.",
    layout: "lado",
    tela: cpa,
    telaAlt: "Página inicial do minhaCPA, com o nome em letras gigantes e uma questão de treino na frente",
  },
  {
    id: "stadium",
    nome: "Stadium Futsal",
    tipo: "proprio",
    resumo: "Site do time de futsal de base de Osasco.",
    descricao:
      "Resultados, tabelas, artilharia e campanhas do Stadium na Federação Paulista de Futsal. Um script lê as súmulas oficiais e atualiza o site, sem ninguém digitar placar.",
    feito: [
      "Sincronização com a Súmula Online da federação",
      "Filtro por categoria, temporada e campeonato",
      "Inscrição para a peneira, preenchida pelo responsável do atleta",
    ],
    tecnologias: ["HTML", "CSS", "JavaScript", "Node.js", "Supabase", "Vercel"],
    site: "https://stadium-fs.vercel.app",
    codigo: "https://github.com/matheus-sigoli/Stadium-Futsal",
    layout: "amplo",
    tela: stadium,
    telaAlt: "Seção de resultados do Stadium Futsal, com filtros de categoria e a lista de jogos do Sub-18",
    capa: stadiumCapa,
    celular: stadiumCelular,
  },
  {
    id: "ms",
    nome: "MS Imports",
    tipo: "proprio",
    resumo: "Loja online de camisas de futebol e chuteiras.",
    descricao:
      "Loja completa, do catálogo ao pedido. O cliente paga com Pix ou cartão, ou fecha pelo WhatsApp, e acompanha a compra na própria conta.",
    feito: [
      "Pagamento por Mercado Pago, InfinitePay ou WhatsApp",
      "Painel para cuidar de produtos, pedidos e cupons",
      "Guia de tamanhos para camisas e chuteiras",
    ],
    tecnologias: ["HTML", "CSS", "JavaScript", "Supabase", "Mercado Pago", "Vercel"],
    site: "https://ms-imports-eta.vercel.app",
    codigo: "https://github.com/matheus-sigoli/ms-imports",
    layout: "invertido",
    tela: ms,
    telaAlt: "Página inicial da MS Imports, com uma etiqueta de envio e uma camisa amarela carimbada como conferida",
  },
  {
    id: "joga",
    nome: "Joga Bonito",
    tipo: "proprio",
    resumo: "Loja, API e aplicativo do projeto integrado da faculdade.",
    descricao:
      "Projeto do PIM IV na UNIP: uma loja de artigos de futebol com site, API, banco de dados e aplicativo de celular. A versão no ar é uma demonstração, com pagamento simulado.",
    feito: [
      "Site acessível, com Libras, alto contraste e ajuste de letra",
      "API em .NET com SQL Server e aplicativo em Flutter",
      "Testes automáticos a cada envio de código",
    ],
    tecnologias: ["JavaScript", ".NET 8", "SQL Server", "Flutter", "Docker", "GitHub Actions"],
    site: "https://joga-bonito-sigma.vercel.app",
    codigo: "https://github.com/matheus-sigoli/Joga-Bonito",
    credito: "Feito em grupo com Caio Henrique, Antônio Roberto, Bernardo Rodrigues e Gustavo Henrico.",
    layout: "lado",
    tela: joga,
    telaAlt: "Página inicial da Joga Bonito, com o título Camisas e chuteiras de futebol sobre fundo verde",
  },
  {
    id: "lofs",
    nome: "LOFS",
    tipo: "proprio",
    resumo: "Sistema para uma liga de futsal fictícia.",
    descricao:
      "A Liga Osasquense de Futsal não existe, mas o sistema sim: campeonatos, tabela, súmula ao vivo e ranking. Foi onde resolvi regras difíceis, como desempate e permissão por partida.",
    feito: [
      "Classificação calculada pelo banco, com critérios de desempate",
      "Geração automática da tabela de jogos e do mata-mata",
      "Dados pessoais dos atletas separados e protegidos",
    ],
    tecnologias: ["Next.js", "Supabase", "PostgreSQL", "Tailwind CSS", "Firecrawl"],
    codigo: "https://github.com/matheus-sigoli/LOFS",
    aviso: "Demonstração em pausa no momento. O código está completo no GitHub.",
    layout: "marca",
    tela: lofs,
    telaAlt: "Escudo da LOFS, em verde, branco e vermelho, com uma bola de futsal",
  },
  {
    id: "grana",
    nome: "MyGrana",
    tipo: "proprio",
    resumo: "Controle financeiro pessoal em um painel só.",
    descricao:
      "Contas, cartões, investimentos e metas no mesmo lugar. Mostra o patrimônio, os gastos do mês e uma previsão de saldo para os próximos seis meses.",
    feito: [
      "Importação de extratos por Open Finance, OFX e CSV",
      "Carteira de investimentos com análise de diversificação",
      "Instala no celular e avisa por notificação",
    ],
    tecnologias: ["Next.js", "Supabase", "PostgreSQL", "Web Push", "Vercel"],
    site: "https://mygrana.vercel.app",
    codigo: "https://github.com/matheus-sigoli/My-Grana",
    aviso: "Login e cadastro em pausa no momento.",
    layout: "lado",
    tela: grana,
    telaAlt: "Tela de entrada do MyGrana, com a frase Seu dinheiro, enfim no lugar e o formulário de login",
  },
];
