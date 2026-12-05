# Tinta para Madeira — tintaparamadeira.com.br

Landing page estática (HTML5 + CSS3 + JavaScript puro) dedicada à **Tinta para Madeira da Criando Cores**: 1 litro, à base de água, acabamento fosco, 31 cores e rolinho de espuma de 5cm de brinde. Os botões de compra levam para a Shopee e o Mercado Livre.

Sem frameworks, sem CDN, sem fontes externas, sem rastreadores, sem banco de dados.

| Lighthouse (local) | Performance | Acessibilidade | Boas práticas | SEO |
|---|---|---|---|---|
| Mobile | 100 | 100 | 100 | 100 |
| Desktop | 100 | 100 | 100 | 100 |

Relatórios completos: [`docs/RELATORIO-PERFORMANCE.md`](docs/RELATORIO-PERFORMANCE.md), [`docs/RELATORIO-SEO.md`](docs/RELATORIO-SEO.md) e **[`docs/PENDENCIAS.md`](docs/PENDENCIAS.md) — leia antes de publicar.**

---

## Estrutura

```
tintaparamadeira/
├── index.html                    Landing page (CSS crítico/inteiro embutido)
├── politica-de-privacidade.html
├── termos-de-uso.html
├── 404.html                      (noindex)
├── robots.txt
├── sitemap.xml                   (com extensão de imagens)
├── favicon.svg
├── _headers                      Cache + segurança (Cloudflare Pages)
├── _redirects                    Esconde pastas de desenvolvimento (Cloudflare Pages)
├── CNAME / .nojekyll             Domínio próprio no GitHub Pages
├── css/style.min.css             Usado pelas páginas internas
├── js/script.min.js              Galeria, comparador, menu, eventos (defer)
├── assets/
│   ├── images/produto/           Foto do produto, embalagem com rolinho e logomarca Criando Cores (1x/2x)
│   ├── images/cores/             31 embalagens × 3 tamanhos (96, 560, 1000 px)
│   ├── images/banners/           Banners oficiais + imagem Open Graph (1200×630)
│   ├── images/antes-depois/      Ilustrações SVG (substituir por fotos reais)
│   ├── images/aplicacoes/        Reservado para fotos reais de aplicações
│   └── icons/                    (ícones estão num sprite SVG embutido no HTML)
│
├── src/style.css · src/script.js Código-fonte legível (edite aqui)
├── tools/                        Scripts de build (não publicados)
│   ├── build.py                  Gera HTML, CSS/JS minificados, sitemap, _headers
│   ├── conteudo.py               Todos os textos da página e do FAQ
│   ├── cores.json                31 cores: nome, slug da imagem, amostra aproximada, ALT
│   ├── process_images.py         Converte originais → WebP otimizado
│   └── gen_ilustracoes.py        Gera as ilustrações SVG de antes/depois
└── docs/                         Relatórios e Lighthouse (não publicados)
```

`src/`, `tools/` e `docs/` não são referenciados pelo site. No Cloudflare Pages, o `_redirects` responde 404 para eles. No GitHub Pages eles ficam acessíveis por URL direta (não contêm nada sensível); se preferir, publique a partir de uma branch só com os arquivos finais.

## Como alterar o site

Requisitos: Python 3.9+ com Pillow (`pip install pillow`) e, opcionalmente, Node.js (para minificar com esbuild).

```bash
npm install --no-save esbuild
```

```bash
python3 tools/build.py
```

- **Textos, FAQ, botões:** `tools/conteudo.py` → rode o build.
- **Estilos / scripts:** `src/style.css`, `src/script.js` → rode o build.
- **Imagens das cores:** coloque os originais (`01-amarelo-gema.png` … e `1.webp` … `7.webp`) numa pasta e rode `python3 tools/process_images.py /caminho/dos/originais`.
- Sempre rode `tools/build.py` depois de mudar o CSS: ele **recalcula o hash da CSP** no `_headers`. Se o `_headers` não for atualizado, o navegador bloqueia o CSS embutido.
- Os links de compra ficam nas constantes `SHOPEE` e `ML` em `tools/build.py` e `tools/conteudo.py`.

---

## Publicação

### Opção recomendada: GitHub + Cloudflare Pages

1. **GitHub:** crie um repositório (ex.: `tintaparamadeira`) e envie esta pasta:
   ```bash
   git init && git add . && git commit -m "Landing page Tinta para Madeira"
   ```
   ```bash
   git branch -M main && git remote add origin https://github.com/SEU-USUARIO/tintaparamadeira.git && git push -u origin main
   ```
2. **Cloudflare Pages:** painel Cloudflare → *Workers & Pages* → *Create* → *Pages* → *Connect to Git* → escolha o repositório.
   - Framework preset: **None**
   - Build command: *(vazio)*
   - Build output directory: **`/`**
3. **Domínio próprio:** no projeto Pages → *Custom domains* → adicione `tintaparamadeira.com.br` e também `www.tintaparamadeira.com.br`.
   - Se o domínio já usa DNS da Cloudflare, os registros são criados automaticamente.
   - Se o domínio está em outro registrador (ex.: Registro.br), primeiro adicione o site na Cloudflare (*Add a domain*) e troque os **servidores DNS** no Registro.br para os informados pela Cloudflare.
4. **HTTPS:** o certificado é emitido automaticamente. Em *SSL/TLS → Edge Certificates*, ative **Always Use HTTPS** (HTTP → HTTPS) e, depois de testar, **HSTS**.
5. **www → sem www:** em *Rules → Redirect Rules* (ou *Bulk Redirects*), crie:
   - Quando: *Hostname* igual a `www.tintaparamadeira.com.br`
   - Redirecionar para: `https://tintaparamadeira.com.br${http.request.uri.path}` (dinâmico), código **301**, preservar query string.
   O `_redirects` do Pages não faz redirecionamento entre hostnames, por isso use a regra do painel.
6. **Compressão:** Brotli/Gzip são aplicados automaticamente pela Cloudflare.

### Alternativa: GitHub Pages

1. Envie o repositório ao GitHub (passo 1 acima).
2. *Settings → Pages → Source:* `Deploy from a branch` → `main` / `(root)`.
3. *Custom domain:* `tintaparamadeira.com.br` (o arquivo `CNAME` já existe). Marque **Enforce HTTPS** quando disponível.
4. DNS do domínio (Registro.br ou Cloudflare) para o apex:
   - Registros **A**: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - Registro **CNAME** `www` → `SEU-USUARIO.github.io` (o GitHub redireciona www → apex automaticamente).
5. **Limitações do GitHub Pages:** ele **ignora `_headers` e `_redirects`**. Não há CSP/HSTS por cabeçalho nem cache longo personalizado (o cache padrão é de 10 minutos). Para ter esses recursos, coloque a Cloudflare (proxy laranja) na frente e recrie os cabeçalhos em *Rules → Transform Rules → Modify Response Header* com os valores do arquivo `_headers`.

### Depois de publicar

1. Abra `https://tintaparamadeira.com.br/` e `http://www.tintaparamadeira.com.br/` e confirme que ambos terminam em `https://tintaparamadeira.com.br/`.
2. Teste no [PageSpeed Insights](https://pagespeed.web.dev/) (mobile e desktop).
3. Valide os dados estruturados no [Rich Results Test](https://search.google.com/test/rich-results) e no [Schema Markup Validator](https://validator.schema.org/).
4. **Google Search Console:** adicione a propriedade de *Domínio* `tintaparamadeira.com.br` e verifique pelo registro TXT no DNS (não exige arquivo no site). Em *Sitemaps*, envie `https://tintaparamadeira.com.br/sitemap.xml`. Em *Inspeção de URL*, inspecione a home e clique em **Solicitar indexação**.
5. **Bing Webmaster Tools:** importe a propriedade do Search Console e envie o mesmo sitemap.

---

## Medição (GA4 / GTM) — preparada, não ativada

Nenhum rastreador é carregado. O `js/script.min.js` já envia eventos para `window.dataLayer` (e para `gtag()`, se existir):

| Evento | Quando | Parâmetros |
|---|---|---|
| `click_shopee` | clique em qualquer botão da Shopee | `marketplace`, `section` (hero, porta, galeria_cores, cta_final, barra…), `color` (cor selecionada na galeria), `link_url` |
| `click_mercado_livre` | clique em qualquer botão do Mercado Livre | idem |
| `select_color` | escolha de cor na galeria | `color`, `color_index` |
| `open_product_image` | ampliação da imagem | `color` |
| `interact_before_after` | primeira interação com o comparador | `project` |
| `open_faq` | abertura de uma pergunta | `question` |

Para ativar (respeitando a LGPD):
1. Implemente um banner de consentimento (Consent Mode v2) **antes** de carregar o GTM/GA4.
2. Carregue o GTM só após o consentimento; no GTM, crie gatilhos de *Evento personalizado* com os nomes acima.
3. Atualize a CSP do `_headers` (`script-src`, `img-src`, `connect-src`) com `https://www.googletagmanager.com` e `https://*.google-analytics.com`, por exemplo.
4. Atualize a Política de Privacidade (seção 3).

## Segurança

- HTTPS obrigatório, sem conteúdo misto e sem dependências externas.
- CSP restritiva (`default-src 'self'`; CSS embutido liberado apenas por hash SHA-256; nenhum script inline).
- `Referrer-Policy: strict-origin-when-cross-origin`, `X-Content-Type-Options`, `X-Frame-Options`, `Permissions-Policy`, HSTS.
- Links comerciais com `target="_blank" rel="sponsored noopener noreferrer"`.
- Não há credenciais, tokens ou dados pessoais no repositório.
