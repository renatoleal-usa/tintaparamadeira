# Relatório de performance — tintaparamadeira.com.br

Medições locais com **Lighthouse 12** (Chromium headless) e um servidor com gzip e a mesma CSP do `_headers`. Relatórios completos: [`lighthouse/mobile.html`](lighthouse/mobile.html) e [`lighthouse/desktop.html`](lighthouse/desktop.html).

As pontuações são medições de laboratório, não garantias. Após a publicação, confirme no PageSpeed Insights, que mede rede real e dados de campo (CrUX).

## Resultados

| | Performance | Acessibilidade | Boas práticas | SEO |
|---|---|---|---|---|
| **Mobile** (Moto G simulado, 4G lento) | **100** | **100** | **100** | **100** |
| **Desktop** | **100** | **100** | **100** | **100** |

| Métrica | Mobile | Desktop | Meta |
|---|---|---|---|
| LCP | 0,8 s | 0,3 s | < 2,5 s ✅ |
| FCP | 0,8 s | 0,2 s | — |
| CLS | 0 | 0 | < 0,1 ✅ |
| TBT (aproxima o INP) | 30–70 ms | 0 ms | INP < 200 ms ✅ |
| Speed Index | 0,8 s | 0,2 s | — |

## Orçamento de peso

| Recurso | Meta | Resultado |
|---|---|---|
| HTML comprimido | ≤ 40 KB | **25 KB** gzip, já incluindo todo o CSS, o sprite de ícones e o JSON-LD |
| CSS comprimido | ≤ 20 KB | **5 KB** gzip (16,8 KB minificado) |
| JS comprimido | ≤ 15 KB | **1,9 KB** gzip (4,8 KB minificado) |
| Imagem principal (LCP) | ≤ 100 KB | **62 KB** (760 px) · 32 KB (480 px) · 101 KB (1100 px, só em telas grandes de alta densidade) |
| Miniaturas das cores | 5–20 KB | **~2 KB** cada (96 px) |
| Imagens da vitrine | — | ~27 KB cada (560 px) |
| Imagens ampliadas | ≤ 100 KB | **~66 KB** cada (1000 px, carregadas só ao ampliar) |
| Antes/depois | ≤ 120 KB | **1–3 KB** cada (SVG ilustrativo) |
| Transferência inicial mobile | < 250 KB | **~100 KB** (inclui a logomarca, 5,6 KB) |
| Transferência inicial desktop | — | 157 KB |
| Página inteira rolada | ≤ 3 MB | **380 KB** mobile · **583 KB** desktop (44 requisições) |

O total armazenado em `assets/` é de 3,9 MB. Isso inclui as 31 imagens ampliadas, que só são baixadas quando o visitante clica em "Ampliar".

## Técnicas aplicadas

- **Zero requisições bloqueantes:** o CSS minificado vai embutido no `<head>` da home, liberado na CSP por hash SHA-256. O JS é externo com `defer`. Não há fontes externas: a página usa a pilha de fontes do sistema.
- **Imagem LCP** com `fetchpriority="high"`, sem lazy, e `srcset` em 480/760/1100 px com `sizes` precisos.
- `loading="lazy"` e `decoding="async"` em todas as outras imagens. Apenas 2 imagens carregam na abertura.
- `width`/`height` em todas as imagens, além de `aspect-ratio` no CSS, o que resulta em CLS 0.
- A barra fixa mobile reserva espaço com `padding-bottom` no `body` e respeita `env(safe-area-inset-bottom)`.
- WebP com `method=6`. Ícones em sprite SVG único com `<use>`, sem requisições extras. A imagem Open Graph é JPEG, para compatibilidade com WhatsApp e Facebook.
- **Galeria:** o HTML traz só miniaturas leves. A vitrine troca a imagem de 560 px sob demanda, e a de 1000 px só carrega ao ampliar, dentro de um `<dialog>` nativo.
- **Comparador:** usa `clip-path` com uma variável CSS controlada por `<input type="range">` (teclado nativo) e Pointer Events (mouse e toque), sem reflow de layout.
- **FAQ** com `<details>/<summary>` nativos, sem JS para abrir e fechar.
- `prefers-reduced-motion` desativa transições e rolagem suave. Não há carrosséis automáticos, vídeos ou GIFs.
- **Cache (`_headers`):** CSS e JS com `immutable` por 1 ano, usando versionamento por hash (`?v=`). Imagens com 30 dias e `stale-while-revalidate`. HTML sempre revalidado. Brotli/Gzip ficam a cargo da Cloudflare.

## Responsividade e acessibilidade testadas

- Larguras 320, 375, 390, 430, 768, 1024, 1440 e 1920 px: sem rolagem horizontal e sem erros de console.
- iPhone 13 emulado: barra fixa visível, menu compacto acessível (`aria-expanded`, fecha com ESC e ao navegar) e comparador funcionando por toque.
- Teclado: link "Pular para o conteúdo", foco visível, setas e Home/End na lista de cores, Enter para selecionar, ESC fecha a ampliação, setas no comparador e nas abas de projeto.
- Leitores de tela: `aria-current` na cor selecionada, região `aria-live` anunciando a cor, `aria-valuetext` no comparador e tabelas com `scope` e `caption`.
- Contraste aprovado pelo Lighthouse. O laranja da Shopee foi escurecido (`#c63a14`) para garantir contraste com o texto branco. O amarelo do Mercado Livre usa texto azul-escuro.

## Testes funcionais automatizados (Playwright) — 24/24 aprovados

Destino e atributos dos 22 links comerciais · ausência dos links originais · seleção de cor (nome, imagem, `aria-current`) · navegação por setas e Enter · ampliação abre, carrega 1000 px e fecha com ESC · comparador por teclado, mouse e toque · troca de projeto · FAQ · eventos `dataLayer` com seção e cor · menu mobile · barra fixa só no mobile · 31 cores no HTML inicial na ordem correta · nenhum erro de console.
