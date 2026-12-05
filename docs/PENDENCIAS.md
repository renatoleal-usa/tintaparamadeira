# Pendências antes da publicação

## Por que existem pendências

Os anúncios de referência ([Shopee](https://shopee.com.br/product/1284850235/58224043160/) e [Mercado Livre](https://www.mercadolivre.com.br/tinta-para-madeira-base-agua-1l-com-rolinho-5cm-moveis-e-mdf/up/MLBU5920146767)) **não puderam ser acessados** no ambiente de desenvolvimento: a rede bloqueou os dois domínios.

Por isso o conteúdo técnico usa só três fontes:

1. O briefing do projeto.
2. O título do anúncio do Mercado Livre (presente na URL): "base água, 1L, com rolinho 5cm, móveis e MDF".
3. As imagens oficiais fornecidas, isto é, a embalagem e os banners.

Nenhum dado técnico foi inventado. Os itens abaixo precisam ser validados por alguém com acesso à embalagem ou aos anúncios.

## 1. Informações técnicas pendentes

| # | Informação | Situação na página | O que fazer |
|---|---|---|---|
| 1 | **Rendimento** (m² por litro e por demão) | Omitido da ficha. O FAQ orienta a consultar a embalagem. | Informar o valor oficial → incluir na ficha técnica e no FAQ 12. |
| 2 | **Tempo de secagem** (ao toque / entre demãos) | Omitido. O passo a passo e o FAQ 14 explicam o conceito e mandam consultar a embalagem. | Informar → ficha, passo 4 e FAQ 14. |
| 3 | **Tempo de cura total** | Omitido. O FAQ 15 explica o conceito. | Informar → ficha, passo 5 e FAQ 15. |
| 4 | **Número de demãos recomendado** | Omitido (FAQ 13). | Informar. |
| 5 | **Diluição** | Página diz "pronta para uso, misturar antes de usar" (fonte: banners oficiais "Pronta para uso" e "Misture antes de usar"). | Confirmar que não há diluição recomendada. |
| 6 | **Ferramentas de aplicação** (rolo, pincel, pistola?) | Página cita o rolinho de espuma e "outra ferramenta indicada na embalagem". | Confirmar se pincel ou pistola são recomendados. |
| 7 | **Lixamento** antes de pintar | Tratado como boa prática geral (FAQ 6). | Confirmar a orientação oficial. |
| 8 | **Aplicação sobre verniz / tinta antiga / MDF revestido (BP, melamínico)** | Página recomenda preparação e teste em área pequena (FAQ 4, 7 e 8). | Confirmar a compatibilidade e as exigências. |
| 9 | **Uso externo** (sol/chuva) | Página diz explicitamente "não confirmado" (FAQ 22, seções Porta e Onde aplicar). | Confirmar. Se for indicado para área externa, ajustar os textos. |
| 10 | **Odor** | FAQ 11 diz "não informado" e faz observação geral sobre base água. | Confirmar ("baixo odor"?). |
| 11 | **Necessidade de verniz** / compatibilidade com verniz | FAQ 23: "as informações disponíveis não indicam". | Confirmar. |
| 12 | **Limpeza/lavabilidade** após cura | FAQ 24 traz orientação genérica (pano úmido, sabão neutro). | Confirmar se é lavável. |
| 13 | **"Alta cobertura"** | Usado conforme o briefing. | Manter, se a marca confirmar. |
| 14 | **"Não requer fundo primer"** | Usado com base no **selo impresso na embalagem** e no banner "Aplicação direta". | Confirmado pela embalagem. Ainda assim, validar se há exceções (ex.: MDF cru, madeira resinosa). |
| 15 | Validade, composição detalhada, normas, FISPQ | Não citados. | Opcional: incluir se disponível. |
| 16 | Superfícies não indicadas (metal, plástico, azulejo…) | Não citadas. | Opcional. |

Para cada item confirmado, edite `tools/conteudo.py` (FAQ, passo a passo e ficha técnica) e rode `python3 tools/build.py`. As respostas do FAQ são copiadas automaticamente para o JSON-LD `FAQPage`.

## 2. Imagens pendentes

| Imagem | Situação | Ação |
|---|---|---|
| **Antes e depois reais** (cômoda, porta, armário, cadeira, mesa, móvel branco) | O comparador usa **3 ilustrações vetoriais**, identificadas como "Ilustração" em selo, legenda e ALT. Não são atribuídas como resultado real do produto. | Enviar fotos reais e autorizadas (mesmo móvel, mesmo enquadramento e luz, ≥ 1200 px, proporção 4:3). Salvar como `assets/images/antes-depois/tinta-para-madeira-comoda-antes.webp` etc. (≤ 120 KB), trocar os caminhos em `tools/conteudo.py` (lista `projetos`, que aceita 6 projetos) e remover as menções a "ilustração". |
| **Fotos de aplicações** (portas, armários, mesas, cadeiras… pintados) | A seção "Onde aplicar" usa ícones SVG no lugar de fotos. | Enviar fotos reais/autorizadas para `assets/images/aplicacoes/` (WebP, ~600 px, ≤ 60 KB). |
| **Fotos de portas renovadas** | A seção de portas usa o banner oficial "Renove sua madeira – aplicação direta". | Enviar fotos reais de portas pintadas. |
| **Móveis e portas brancas reais** | A seção Branco usa o banner oficial "Um novo visual para sua madeira". | Enviar fotos reais. |
| Banners e fotos do produto | Os banners fornecidos parecem composições digitais de divulgação. São usados como material do produto, não como prova de resultado. | Material da própria marca. |
| Logotipo Criando Cores | **Inserido** no cabeçalho, no rodapé e no JSON-LD (`Brand.logo`): `criando-cores-logo-168/336.webp` e `.png`. | Site oficial: uso confirmado. |

## 3. Prova social

**Ocultada por padrão.** Não há avaliações verificáveis e autorizadas, e não existe marcação `AggregateRating`/`Review`. Para incluir avaliações:

1. Obtenha autorização dos autores ou do vendedor.
2. Use apenas avaliações reais, com a fonte indicada.
3. Não crie dados estruturados de avaliação para conteúdo de terceiros sem seguir as diretrizes do Google.

## 4. Itens comerciais e legais

- **Site oficial:** o site é apresentado como site oficial da Tinta para Madeira, mantido pela Criando Cores. Isso aparece no cabeçalho, no rodapé, nos Termos de Uso e na Política de Privacidade. O JSON-LD declara a `Organization` Criando Cores como publisher e manufacturer.
- **Comissão:** a frase de comissão de afiliados foi removida porque o site é da própria marca. Se os links `s.shopee.com.br` e `meli.la` gerarem comissão para um terceiro, reinclua a divulgação no rodapé (`tools/build.py`) e nos Termos de Uso.
- **Contato, razão social e CNPJ da Criando Cores:** ainda não incluídos, porque não foram fornecidos. Como a Criando Cores é a controladora do site, **recomenda-se incluir** razão social, CNPJ e um e-mail de contato e do encarregado de dados na Política de Privacidade (LGPD, art. 41) e no rodapé. O JSON-LD `Organization` também pode receber `sameAs` com as redes sociais oficiais e o site institucional.
- **Links de compra:** fixos e sem alteração: `https://s.shopee.com.br/8KrPfD5N2F` e `https://meli.la/1nosRVy`. Os links de afiliado podem expirar. Teste periodicamente.
- **Cores por marketplace:** os botões levam ao anúncio geral. O visitante escolhe a cor no marketplace, e a página avisa "selecione a cor X no anúncio". Se houver links específicos por cor, eles podem ser adicionados em `tools/cores.json`.

## 5. Amostras de cor

As bolinhas de cor (`hex` em `tools/cores.json`) foram **extraídas por amostragem das fotos das embalagens**. São representações aproximadas, não códigos oficiais, e a página informa isso. O Branco foi levemente clareado (`#f1f1f0`) para compensar a sombra da foto. Se a marca fornecer códigos oficiais, substitua-os no JSON.
