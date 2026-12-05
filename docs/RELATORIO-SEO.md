# Relatório de SEO — tintaparamadeira.com.br

Auditoria automatizada do HTML gerado (`index.html`) e Lighthouse SEO **100** (mobile e desktop).

## Configurações obrigatórias

| Item | Valor | Status |
|---|---|---|
| Title | `TINTA PARA MADEIRA 1L \| 31 Cores + Rolinho Grátis` (49 caracteres) | ✅ contém "TINTA PARA MADEIRA" |
| Meta description | texto do briefing (144 caracteres) | ✅ contém "TINTA PARA MADEIRA" |
| H1 (único) | `TINTA PARA MADEIRA: Renove seus Móveis e Transforme Ambientes` | ✅ 1 H1 |
| 1º parágrafo | texto do briefing, iniciando com "A TINTA PARA MADEIRA da Criando Cores…" | ✅ |
| Canonical | `https://tintaparamadeira.com.br/` | ✅ |
| Idioma | `<html lang="pt-BR">`, `og:locale pt_BR` | ✅ |
| Meta robots | `index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1` (404: `noindex, follow`) | ✅ |
| Open Graph / Twitter Card | título, descrição, URL e imagem 1200×630 JPEG com ALT | ✅ |
| Favicon | `favicon.svg` | ✅ |
| robots.txt | `Allow: /` + sitemap | ✅ |
| sitemap.xml | 3 URLs canônicas + 35 imagens (extensão `image:`), XML validado | ✅ |
| Meta keywords | não utilizada | ✅ |
| URLs absolutas | todas em `https://tintaparamadeira.com.br/` | ✅ |

## Hierarquia de headings

1 × H1 → 15 × H2 (uma por seção) → 39 × H3. Não há saltos de nível. As 31 cores ficam numa lista (`<ul>`) sob um H3 oculto visualmente. Os títulos obrigatórios aparecem exatamente como no briefing:

- Tinta para Madeira: transforme móveis antigos em peças incríveis
- Por que escolher a Tinta para Madeira da Criando Cores?
- Tinta para pintar madeira, móveis e superfícies de MDF
- **Tinta para porta de madeira: renove suas portas com facilidade**
- **Tinta para pintar madeira: criatividade para renovar seus móveis**
- **Tinta para pintar madeiras: versatilidade para diferentes projetos**
- **Tinta para madeira branca: elegância e luminosidade para seus ambientes**
- **Tinta para Madeira: conheça nossas 31 cores**
- **Antes e depois: veja o poder de transformação da Tinta para Madeira**
- Compre sua Tinta para Madeira e ganhe um rolinho de espuma de 5cm
- Como aplicar a Tinta para Madeira?
- Características técnicas da Tinta para Madeira
- Renovar um móvel ou comprar um novo?
- **Perguntas frequentes sobre Tinta para Madeira**
- Sua próxima transformação começa com a escolha de uma cor

## Palavras-chave (ocorrências no texto visível, ~4.400 palavras)

| Palavra-chave | Ocorrências | Locais principais |
|---|---|---|
| **tinta para madeira** | 49 | title, H1, 1º parágrafo, H2s, ALTs, FAQ |
| **tinta para porta de madeira** | 2 + ALTs/arquivos | H2, FAQ |
| **tinta para pintar madeira** | 6 | H2s, lead, FAQ |
| **tinta para pintar madeiras** | 2 + ALTs/arquivos | H2, texto |
| **tinta para madeira branca** | 3 + ALTs/arquivo | H2, ALT, nome de arquivo |
| complementares (18 termos) | 1 cada | MDF, sem primer, fosca, à base de água, móveis de madeira, armário, mesa, cadeira, restauração, renovar móveis, colorida, 1 litro, branca fosca, portas e móveis, pintar móveis, "qual a melhor tinta para pintar madeira", "como pintar madeira", "como pintar móveis antigos" |

A densidade é natural, sem repetição forçada. A variação "tinta para madeira" é alta porque é o próprio nome do produto. As expressões complementares foram inseridas uma vez cada, em contexto.

## Imagens

- 31 embalagens renomeadas exatamente conforme o briefing (`tinta-para-madeira-amarelo-gema.webp` … `tinta-para-pintar-madeiras-vermelho-dark.webp`), cada uma em 3 tamanhos (`-96`, `-560` e o original de 1000 px).
- 43 `<img>`, todas com `width`/`height`, ALT único e descritivo, **0 ALT duplicado**. O único ALT vazio é o do lightbox, que ainda não tem imagem.
- As palavras-chave ficam distribuídas nos ALTs, nunca todas no mesmo.
- A imagem ampliada de cada cor é linkada no HTML (`<a href="…/cor.webp">`), o que ajuda o Google Imagens a descobri-la.

## Conteúdo rastreável sem JavaScript

Os 31 nomes de cores, na ordem oficial, estão no HTML inicial. Isso foi verificado por teste automatizado. As 28 perguntas e respostas do FAQ (`<details>/<summary>`), a ficha técnica, as tabelas e os textos também estão no HTML. O JavaScript apenas melhora a interação.

## Dados estruturados (JSON-LD, um `@graph`)

| Tipo | Conteúdo |
|---|---|
| `WebSite` | nome, URL, idioma |
| `WebPage` | título, descrição, `primaryImageOfPage`, `about` → produto, `dateModified` |
| `ImageObject` | imagem principal 1100×1100 |
| `ProductGroup` | nome, descrição, `brand` Criando Cores (com `logo`), `variesBy: color`, `productGroupID`, propriedades (1L, fosco, base água, brinde) |
| `hasVariant` | 31 `Product` com `name`, `color`, `image`, `brand` e `url` |
| `FAQPage` | 28 perguntas, com texto idêntico ao visível |

**Ausentes de propósito:** `Offer`/preço, `AggregateRating`/`Review`, GTIN e SKU. Não existem dados reais verificáveis para eles, e o briefing proíbe inventá-los.

**Observações:**

- Sem `Offer`, o Google pode exibir no Rich Results Test o aviso *"Missing field offers"* para Product snippets/Merchant listings. É esperado. Para habilitar o snippet de produto, seria necessário um preço real e atualizado, o que contraria a regra de não exibir preços fixos.
- Desde 2023, o Google limita o rich result de FAQ a sites governamentais e de saúde. A marcação `FAQPage` continua válida e útil para outros mecanismos, mas não haverá destaque de FAQ na busca do Google.
- A validação online (Rich Results Test / Schema Markup Validator) deve ser feita após a publicação, porque esses serviços não puderam ser acessados no ambiente de desenvolvimento. O JSON-LD foi validado localmente: estrutura, tipos e contagens.

## Verificações técnicas executadas

- Links comerciais: 22 links, todos com o destino correto (`s.shopee.com.br/8KrPfD5N2F` e `meli.la/1nosRVy`), `target="_blank"` e `rel="sponsored noopener noreferrer"`. Nenhum link aponta para o anúncio original.
- Âncoras internas: nenhuma quebrada. Arquivos referenciados (111): nenhum inexistente.
- Tags HTML balanceadas nas 4 páginas. Nenhum erro de console em 8 larguras (320 a 1920 px). Nenhuma rolagem horizontal.

## Recomendações pós-publicação

1. Search Console: enviar o sitemap e solicitar a indexação da home.
2. Acompanhar as consultas no relatório *Desempenho* e expandir o FAQ com as dúvidas reais que aparecerem.
3. Substituir as ilustrações de antes e depois por fotos reais. Isso traz ganho de E-E-A-T e de Google Imagens.
4. Após confirmar os dados técnicos (`PENDENCIAS.md`), atualizar a ficha técnica: isso ajuda em consultas como "rendimento tinta para madeira 1 litro".
5. Conteúdo futuro, sem criar páginas finas: guias como "como pintar porta de madeira" ou "como pintar MDF", só quando houver material próprio (fotos e passo a passo reais).
