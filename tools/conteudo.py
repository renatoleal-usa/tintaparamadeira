"""Conteúdo textual da landing page Tinta para Madeira.

Regra editorial: só afirmar o que está confirmado (briefing + embalagem/comunicação
oficial). Dados técnicos não confirmados (rendimento, secagem, cura, uso externo...)
são tratados como "consulte a embalagem" e listados em PENDENCIAS.md.
"""

SHOPEE = "https://s.shopee.com.br/8KrPfD5N2F"
ML = "https://meli.la/1nosRVy"
LINK_S = f'<a href="{SHOPEE}" target="_blank" rel="sponsored noopener noreferrer" data-mkt="shopee">Shopee</a>'
LINK_M = f'<a href="{ML}" target="_blank" rel="sponsored noopener noreferrer" data-mkt="mercado_livre">Mercado Livre</a>'

# --------------------------------------------------------------------------- FAQ (pergunta, resposta HTML)
FAQ = [
    ("O que é a Tinta para Madeira?",
     "<p>É a tinta da Criando Cores desenvolvida para pintar e renovar móveis, portas e superfícies de madeira e MDF. "
     "Ela é à base de água, tem acabamento fosco e alta cobertura, vem em embalagem de 1 litro, está disponível em 31 cores "
     "e acompanha um rolinho de espuma de 5cm de brinde.</p>"),
    ("Qual tinta utilizar para pintar madeira?",
     "<p>Para renovar móveis e peças de decoração, escolha uma tinta formulada especificamente para madeira, com boa cobertura e "
     "acabamento que combine com o estilo do ambiente. A Tinta para Madeira da Criando Cores reúne base água, acabamento fosco, "
     "alta cobertura e 31 cores, além de não requerer fundo primer, conforme indicado na embalagem. Antes de começar, confira se a "
     "superfície e o uso pretendido estão de acordo com as instruções do produto.</p>"),
    ("Qual é a melhor tinta para porta de madeira?",
     "<p>A escolha ideal depende do estado da porta, do ambiente e do acabamento que você deseja. Para renovar portas de madeira em "
     "ambientes internos, a Tinta para Madeira é uma opção prática: aplicação direta sobre superfície firme, limpa e seca, sem "
     "fundo primer, e acabamento fosco elegante. O uso em portas expostas ao sol e à chuva não está confirmado nas informações "
     "disponíveis — nesse caso, consulte a embalagem.</p>"),
    ("Posso utilizar a Tinta para Madeira em MDF?",
     "<p>Sim. O produto é indicado para móveis de madeira e MDF. A superfície deve estar firme, limpa, seca e sem poeira ou gordura. "
     "Em MDF com revestimento liso ou brilhante (como BP, melamínico ou laminado), a aderência depende do tipo de revestimento: "
     "siga as orientações de preparação da embalagem e faça um teste em uma área pequena e discreta.</p>"),
    ("A Tinta para Madeira precisa de primer?",
     "<p>Não. A embalagem traz o selo <strong>“Não requer fundo primer”</strong> e a comunicação oficial indica aplicação direta. "
     "Isso não dispensa a preparação: a madeira precisa estar firme, limpa e seca, sem poeira, gordura, mofo ou partes soltas.</p>"),
    ("É necessário lixar a madeira antes de pintar?",
     "<p>As informações disponíveis pedem uma superfície firme, limpa e seca. Um lixamento leve é uma prática comum para remover "
     "farpas, partes soltas, verniz descascando ou brilho excessivo, o que contribui para a aderência e para um acabamento mais "
     "uniforme. Depois de lixar, remova todo o pó. Siga sempre as orientações da embalagem.</p>"),
    ("Posso pintar móveis que já possuem verniz?",
     "<p>Móveis envernizados costumam ter uma superfície lisa e brilhante, que pode dificultar a aderência de qualquer tinta. "
     "Como orientação geral, remova partes soltas ou descascadas, faça um lixamento leve para quebrar o brilho e limpe bem antes "
     "de pintar. A aplicação diretamente sobre verniz não está confirmada nas informações disponíveis: consulte a embalagem e "
     "faça um teste em uma área pequena.</p>"),
    ("Posso pintar móveis que já possuem tinta?",
     "<p>Se a pintura antiga estiver firme, sem descascados nem bolhas, normalmente basta limpar e, se necessário, lixar levemente "
     "para uniformizar. Tinta solta ou descascando deve ser removida antes. Como a compatibilidade com cada tipo de tinta anterior "
     "pode variar, faça um teste em uma área discreta e siga as instruções da embalagem.</p>"),
    ("A Tinta para Madeira é à base de água?",
     "<p>Sim. A Tinta para Madeira da Criando Cores é à base de água.</p>"),
    ("Qual é o acabamento da Tinta para Madeira?",
     "<p>O acabamento é fosco: uma superfície sem brilho, com aparência suave e sofisticada, muito usada em decoração "
     "contemporânea, escandinava e rústica.</p>"),
    ("A Tinta para Madeira possui cheiro forte?",
     "<p>O nível de odor não está informado nas especificações disponíveis. Tintas à base de água costumam ter odor mais suave do "
     "que produtos à base de solvente, mas recomendamos sempre pintar em ambiente ventilado e seguir as orientações da embalagem.</p>"),
    ("Qual é o rendimento de 1 litro de tinta?",
     "<p>O rendimento oficial por metro quadrado ainda não foi confirmado para esta página. Ele varia conforme o tipo e a absorção "
     "da madeira, a cor original, a cor escolhida, a ferramenta de aplicação e o número de demãos. Consulte a embalagem ou a "
     "descrição do anúncio antes de calcular a quantidade necessária para o seu projeto.</p>"),
    ("Quantas demãos são necessárias?",
     "<p>Depende principalmente do contraste entre a cor original e a cor escolhida — tons claros sobre madeira escura, por exemplo, "
     "costumam exigir mais demãos. Aplique camadas finas e uniformes e siga a quantidade de demãos indicada na embalagem.</p>"),
    ("Quanto tempo demora para secar?",
     "<p>Os tempos oficiais de secagem devem ser consultados na embalagem. Vale lembrar a diferença: a <strong>secagem ao toque</strong> "
     "é quando a superfície já não marca os dedos; o <strong>intervalo entre demãos</strong> é o tempo mínimo para aplicar a camada "
     "seguinte. Temperatura, umidade e espessura da camada influenciam esses prazos.</p>"),
    ("Qual é o tempo de cura total?",
     "<p>A cura total é o período em que a película de tinta atinge sua resistência final — ele é maior do que a secagem ao toque. "
     "Consulte o prazo na embalagem e, até lá, evite apoiar objetos pesados, arrastar itens sobre a superfície ou fazer limpezas "
     "intensas.</p>"),
    ("Preciso diluir a Tinta para Madeira?",
     "<p>A comunicação oficial apresenta o produto como pronto para uso: basta misturar bem antes de aplicar. Não dilua a tinta "
     "sem que essa orientação conste na embalagem.</p>"),
    ("Posso utilizar a tinta para pintar portas de madeira?",
     "<p>Sim. Portas de madeira estão entre as aplicações indicadas para a Tinta para Madeira. Prepare a superfície, retire ou "
     "proteja fechaduras e dobradiças e aplique camadas finas e uniformes. Para portas externas, confirme na embalagem se o uso "
     "é recomendado.</p>"),
    ("Posso utilizar a Tinta para Madeira em armários?",
     "<p>Sim. Armários, guarda-roupas e gabinetes de madeira ou MDF podem ganhar uma nova cor. Remova puxadores, limpe bem a "
     "gordura — principalmente em armários de cozinha — e respeite o tempo de cura antes do uso intenso.</p>"),
    ("Posso pintar mesas e cadeiras de madeira?",
     "<p>Sim. Mesas, cadeiras, bancos e outros móveis de madeira podem ser renovados. Em tampos de mesa sujeitos a calor, umidade "
     "e atrito frequentes, consulte a embalagem sobre a necessidade de proteção adicional.</p>"),
    ("Existe Tinta para Madeira branca?",
     "<p>Sim. A cor <strong>Branco</strong> faz parte da linha e é uma das mais procuradas para móveis, portas e armários. Para um "
     "branco mais quente, também existe a cor <strong>Off White</strong>.</p>"),
    ("Quantas cores estão disponíveis?",
     "<p>São 31 cores: Amarelo Gema, Amarelo Seco, Amêndoa, Ametista, Aquamarine, Azul Country, Azul Folk, Azul Petróleo, "
     "Bege Ginger, Belle Rose, Branco, Cinza Cromo, Cinza Neblina, Dark Blue, Deserto, Grafite, Grão Torrado, Menta, Off White, "
     "Preto, Quartzo Verde, Rosa Balloon, Rosa Cristal, Savana, Sépia, Terracota, Turquesa, Verde Inverno, Verde Oliva, "
     "Verde Profundo e Vermelho Dark.</p>"),
    ("Posso utilizar a Tinta para Madeira em áreas externas?",
     "<p>O uso em áreas externas, com exposição direta ao sol e à chuva, não está confirmado nas informações disponíveis. Antes de "
     "utilizar a tinta fora de casa, consulte a embalagem ou o vendedor.</p>"),
    ("É necessário aplicar verniz após a pintura?",
     "<p>As informações disponíveis não indicam a necessidade de verniz. Se você quiser uma proteção extra em superfícies de uso "
     "muito intenso, confirme antes a compatibilidade do verniz com a tinta na embalagem ou com o vendedor.</p>"),
    ("Como limpar os móveis depois de pintados?",
     "<p>Depois da cura total, use um pano macio levemente umedecido com água e, se necessário, sabão neutro. Evite esponjas "
     "abrasivas, álcool e solventes, que podem marcar o acabamento fosco. Siga também as recomendações da embalagem.</p>"),
    ("O produto acompanha rolinho de espuma?",
     "<p>Sim. Cada embalagem de 1 litro da Tinta para Madeira acompanha um rolinho de espuma de 5cm de brinde, prático para "
     "portas, gavetas, frisos e móveis de menor porte.</p>"),
    ("Onde comprar a Tinta para Madeira da Criando Cores?",
     f"<p>Você pode comprar pela {LINK_S} ou pelo {LINK_M}. Preços, frete, prazos e formas de pagamento são definidos em cada "
     "marketplace.</p>"),
    ("Posso comprar a Tinta para Madeira pela Shopee?",
     f"<p>Sim. Acesse a <a href=\"{SHOPEE}\" target=\"_blank\" rel=\"sponsored noopener noreferrer\" data-mkt=\"shopee\">oferta "
     "na Shopee</a>, escolha a cor desejada entre as 31 opções e finalize a compra na própria plataforma.</p>"),
    ("Posso comprar a Tinta para Madeira pelo Mercado Livre?",
     f"<p>Sim. Acesse a <a href=\"{ML}\" target=\"_blank\" rel=\"sponsored noopener noreferrer\" data-mkt=\"mercado_livre\">oferta "
     "no Mercado Livre</a>, selecione a cor e conclua o pedido no Mercado Livre.</p>"),
]


def mbar(btn):
    return ('<div class="mbar" data-sec="barra_fixa_mobile" aria-label="Comprar">'
            + btn("shopee", "barra", "Shopee") + btn("ml", "barra", "Mercado Livre") + "</div>")


# --------------------------------------------------------------------------- corpo da página
def corpo(x):
    btns, img, banner, icon, cor, CORES, swc, E = (x["btns"], x["img"], x["banner"], x["icon"], x["cor"],
                                                   x["CORES"], x["sw_class"], x["E"])

    def dots(nomes):
        return "".join(f'<span class="{swc(cor(n))}"></span>' for n in nomes)

    hero_src = "assets/images/produto/tinta-para-madeira-1l-com-rolinho-ambiente"
    hero_img = img(f"{hero_src}-760.webp", 760, 760,
                   "Tinta para madeira Criando Cores 1L na cor Branco com rolinho de espuma de 5cm sobre piso de madeira",
                   f"{hero_src}-480.webp 480w, {hero_src}-760.webp 760w, {hero_src}-1100.webp 1100w",
                   "(min-width: 1200px) 520px, (min-width: 960px) 44vw, calc(100vw - 40px)", lazy=False)

    # ---------------- Galeria de cores
    def valt(c):
        return f"Vitrine da Tinta para Madeira 1L Criando Cores na cor {c['nome']}, com rolinho de espuma de 5cm"

    c0 = CORES[0]
    itens = []
    for c in CORES:
        b = f"assets/images/cores/{c['slug']}"
        atual = ' aria-current="true"' if c is c0 else ""
        itens.append(
            f'<li><a href="{b}.webp" data-n="{c["n"]:02d}" data-nome="{E(c["nome"])}" data-hex="{c["hex"]}" '
            f'data-m="{b}-560.webp" data-alt="{E(valt(c))}"{atual}>'
            f'<img src="{b}-96.webp" width="96" height="96" alt="{E(c["alt"])}" loading="lazy" decoding="async">'
            f'<span class="sw {swc(c)}" aria-hidden="true"></span>{E(c["nome"])}<span class="num">Cor {c["n"]:02d}</span></a></li>')
    lista = "\n".join(itens)

    aplicacoes = [
        ("door", "Portas de madeira", "Portas internas de quarto, banheiro e sala ganham cor e personalidade."),
        ("cabinet", "Armários", "Use como tinta para armário de madeira na cozinha, na lavanderia ou no escritório."),
        ("wardrobe", "Guarda-roupas", "Renove o maior móvel do quarto sem precisar substituí-lo."),
        ("table", "Mesas", "Uma tinta para mesa de madeira que deixa mesas de jantar, de centro e escrivaninhas com cara de novas."),
        ("chair", "Cadeiras", "Tinta para cadeira de madeira e bancos em composições coloridas e criativas."),
        ("drawers", "Cômodas", "Cômodas antigas viram peças de destaque com uma tinta para restauração de móveis prática."),
        ("night", "Criados-mudos", "Mesas de cabeceira que combinam com a nova decoração do quarto."),
        ("shelf", "Estantes", "Estantes e nichos que valorizam livros e objetos."),
        ("wall", "Prateleiras", "Prateleiras na cor da parede ou em contraste, você escolhe."),
        ("side", "Aparadores", "Aparadores e buffets para um hall de entrada marcante."),
        ("bed", "Cabeceiras", "Cabeceiras de madeira em tons suaves ou intensos."),
        ("mdf", "Móveis de MDF", "Uma tinta para MDF que renova peças com acabamento fosco uniforme."),
        ("frame", "Objetos decorativos", "Caixas, bandejas, molduras e peças de artesanato em madeira."),
    ]
    apps = "\n".join(f'<li>{icon(i)}<h3>{t}</h3><p>{d}</p></li>' for i, t, d in aplicacoes)

    estilos = [
        ("Escandinavo e minimalista", ["Branco", "Off White", "Menta", "Cinza Neblina"],
         "Tons claros e neutros que ampliam o ambiente e combinam com madeira natural e plantas."),
        ("Contemporâneo e urbano", ["Grafite", "Cinza Cromo", "Preto", "Deserto"],
         "Escuros foscos que trazem sofisticação para portas, aparadores e estantes."),
        ("Rústico e country", ["Azul Country", "Terracota", "Amêndoa", "Bege Ginger"],
         "Cores acolhedoras para cômodas, mesas e cadeiras com alma de casa de campo."),
        ("Clássico e elegante", ["Verde Inverno", "Dark Blue", "Vermelho Dark", "Verde Profundo"],
         "Tons profundos que valorizam frisos, molduras e móveis de linhas tradicionais."),
        ("Boho e natural", ["Savana", "Sépia", "Amarelo Gema", "Verde Oliva"],
         "Paleta terrosa que conversa com fibras naturais, cerâmica e madeira crua."),
        ("Lúdico e infantil", ["Rosa Cristal", "Azul Folk", "Amarelo Seco", "Aquamarine"],
         "Cores suaves e alegres para quartos de criança, brinquedos e nichos."),
    ]
    est = "\n".join(
        f'<div class="style"><div class="style__sw" aria-hidden="true">{dots(n)}</div><div><h3>{t}</h3>'
        f'<p>{d}</p><p class="note">{", ".join(n)}</p></div></div>' for t, n, d in estilos)

    faq = "\n".join(f"<details><summary>{q}</summary><div>{a}</div></details>" for q, a in FAQ)

    ba_a = "assets/images/antes-depois/"
    projetos = [
        ("comoda", "Cômoda", "tinta-para-madeira-comoda", "Verde Oliva",
         "Ilustração de cômoda de madeira desgastada antes da pintura",
         "Ilustração da mesma cômoda pintada na cor Verde Oliva com puxadores dourados",
         "Cômoda antiga renovada na cor Verde Oliva — ilustração digital."),
        ("porta", "Porta", "tinta-para-porta-de-madeira", "Grafite",
         "Ilustração de porta de madeira com almofadas antes da pintura",
         "Ilustração da mesma porta pintada na cor Grafite com acabamento fosco",
         "Porta de madeira transformada com a cor Grafite — ilustração digital."),
        ("armario", "Armário branco", "tinta-para-madeira-branca-armario", "Branco",
         "Ilustração de armário de madeira de duas portas antes da pintura",
         "Ilustração do mesmo armário pintado na cor Branco",
         "Armário de madeira renovado com tinta para madeira branca — ilustração digital."),
    ]
    tabs = []
    for i, (pid, rot, slug, nc, aa, ad, cap) in enumerate(projetos):
        sel = "true" if i == 0 else "false"
        tabs.append(
            f'<button type="button" role="tab" aria-selected="{sel}" aria-controls="ba" tabindex="{0 if i == 0 else -1}" '
            f'data-proj="{pid}" data-a="{ba_a}{slug}-antes-ilustracao.svg" data-d="{ba_a}{slug}-depois-ilustracao.svg" '
            f'data-alt-a="{aa}" data-alt-d="{ad}" data-cap="{cap}" data-tag="Ilustração · {nc}">{rot}</button>')
    p0 = projetos[0]

    branco = cor("Branco")
    pb = f"assets/images/cores/{branco['slug']}"

    return f"""
<main id="conteudo">

<section class="hero" id="inicio" data-sec="hero" aria-labelledby="h1">
<div class="wrap hero__grid">
<div class="hero__txt">
<p class="hero__emo">Dê uma nova vida aos seus móveis sem precisar comprar móveis novos.</p>
<h1 id="h1">TINTA PARA MADEIRA: Renove seus Móveis e Transforme Ambientes</h1>
<p>A TINTA PARA MADEIRA da Criando Cores é ideal para renovar móveis, portas, armários e superfícies de MDF com praticidade. À base de água, possui acabamento fosco, alta cobertura e 31 opções de cores para transformar seus ambientes. E você ainda recebe um rolinho de espuma de 5cm de brinde!</p>
<ul class="chips" aria-label="Destaques do produto">
<li>{icon("layers")}Embalagem de 1 litro</li>
<li>{icon("drop")}À base de água</li>
<li>{icon("matte")}Acabamento fosco</li>
<li>{icon("spark")}Alta cobertura</li>
<li>{icon("shield")}Não requer fundo primer</li>
</ul>
<div class="dots-wrap"><div class="dots" aria-hidden="true">{dots(["Terracota", "Amarelo Gema", "Verde Oliva", "Azul Country", "Rosa Balloon", "Grafite", "Off White", "Turquesa"])}</div><a href="#cores">Veja as 31 cores disponíveis</a></div>
{btns("hero")}
<p class="btn-note">Você conclui a compra com segurança no marketplace de sua preferência.</p>
</div>
<div class="hero__media">
{hero_img}
<p class="seal"><span><b>Brinde</b>rolinho de espuma 5cm</span></p>
</div>
</div>
</section>

<section class="strip" aria-label="Diferenciais da Tinta para Madeira">
<div class="wrap">
<ul>
<li>{icon("palette")}31 cores disponíveis</li>
<li>{icon("drop")}À base de água</li>
<li>{icon("matte")}Acabamento fosco</li>
<li>{icon("layers")}Alta cobertura</li>
<li>{icon("roller")}Fácil aplicação</li>
<li>{icon("gift")}Rolinho de brinde</li>
<li>{icon("shield")}Não requer fundo primer</li>
</ul>
</div>
</section>

<section class="sec" id="conheca" aria-labelledby="t-conheca">
<div class="wrap split">
<div>
<span class="eyebrow">Transforme o que você já tem</span>
<h2 id="t-conheca">Tinta para Madeira: transforme móveis antigos em peças incríveis</h2>
<p class="lead">Seus móveis merecem uma segunda chance. Aquela cômoda herdada, a porta marcada pelo tempo ou o armário que já não combina com a casa podem ganhar uma nova história com uma única lata de tinta.</p>
<p>A Tinta para Madeira da Criando Cores foi pensada para quem quer renovar a decoração com as próprias mãos. A fórmula à base de água oferece alta cobertura e um acabamento fosco aveludado, que valoriza o desenho do móvel e se encaixa em diferentes estilos — do minimalista ao rústico. Por ser uma tinta para madeira à base de água e de fácil aplicação, é uma ótima escolha também para quem vai pintar móveis pela primeira vez.</p>
<p>Em vez de descartar peças em bom estado estrutural, você aproveita o que já tem, personaliza com a cor que combina com o seu ambiente e economiza na comparação com a compra de um móvel novo. É criatividade, economia e afeto em um mesmo projeto.</p>
<ul class="ticks">
<li>Tinta para móveis de madeira, portas, armários e peças de MDF.</li>
<li>Aplicação direta, sem fundo primer, sobre superfície firme, limpa e seca.</li>
<li>31 cores para criar combinações únicas.</li>
<li>Rolinho de espuma de 5cm incluso para começar a pintar.</li>
</ul>
</div>
<div>
{banner("tinta-para-madeira-renove-seus-moveis", "Tinta para madeira Criando Cores 1L na cor Branco com rolinho, em sala com cômoda branca e piso de madeira")}
</div>
</div>
</section>

<section class="sec sec--white" id="beneficios" aria-labelledby="t-beneficios">
<div class="wrap">
<div class="head head--c">
<span class="eyebrow">Benefícios</span>
<h2 id="t-beneficios">Por que escolher a Tinta para Madeira da Criando Cores?</h2>
<p class="lead">Uma nova cor. Um novo ambiente. Conheça os diferenciais que tornam a renovação dos seus móveis mais simples.</p>
</div>
<div class="grid grid--3">
<div class="card">{icon("layers")}<h3>Alta cobertura</h3><p>Pigmentação pensada para cobrir bem a superfície e entregar cor uniforme ao seu projeto.</p></div>
<div class="card">{icon("matte")}<h3>Acabamento fosco sofisticado</h3><p>Uma tinta fosca para madeira: sem brilho, com aparência suave e elegante, alinhada às tendências de decoração.</p></div>
<div class="card">{icon("drop")}<h3>Tecnologia à base de água</h3><p>Fórmula à base de água, prática para quem pinta em casa e gosta de fazer com as próprias mãos.</p></div>
<div class="card">{icon("roller")}<h3>Praticidade na aplicação</h3><p>Pronta para uso: é só misturar e aplicar com rolinho ou pincel sobre a superfície preparada.</p></div>
<div class="card">{icon("shield")}<h3>Dispensa fundo primer</h3><p>Uma tinta para madeira sem primer: a embalagem indica que não requer fundo primer, com aplicação direta sobre madeira firme, limpa e seca.</p></div>
<div class="card">{icon("coin")}<h3>Renovação econômica</h3><p>Uma tinta para renovar móveis em vez de substituí-los, direcionando seu orçamento para o que importa.</p></div>
<div class="card">{icon("spark")}<h3>Personalização de ambientes</h3><p>Crie contrastes, destaque uma peça ou harmonize o cômodo inteiro com a sua paleta.</p></div>
<div class="card">{icon("palette")}<h3>31 cores exclusivas</h3><p>De neutros atemporais a tons intensos: 31 cores, infinitas possibilidades de transformação.</p></div>
<div class="card">{icon("gift")}<h3>Rolinho de espuma incluso</h3><p>Cada embalagem acompanha um rolinho de espuma de 5cm para você começar a pintar.</p></div>
</div>
</div>
</section>

<section class="sec" id="onde-aplicar" aria-labelledby="t-onde">
<div class="wrap">
<div class="head">
<span class="eyebrow">Onde aplicar</span>
<h2 id="t-onde">Tinta para pintar madeira, móveis e superfícies de MDF</h2>
<p class="lead">Da porta de entrada do quarto à caixinha de artesanato: veja onde a Tinta para Madeira pode transformar seu dia a dia. Em todos os casos, a superfície deve estar firme, limpa e seca.</p>
</div>
<ul class="apps">
{apps}
</ul>
<p class="note">Uso em áreas externas, com exposição direta a sol e chuva, não confirmado — consulte a embalagem.</p>
</div>
</section>

<section class="sec sec--white" id="porta" aria-labelledby="t-porta">
<div class="wrap split split--rev">
<div>
<span class="eyebrow">Portas renovadas</span>
<h2 id="t-porta">Tinta para porta de madeira: renove suas portas com facilidade</h2>
<p>Portas ocupam uma área grande na parede e influenciam muito a percepção do ambiente. Por isso, pintar uma porta de madeira antiga é uma das formas mais rápidas de mudar a cara de um quarto, de um corredor ou da sala — sem obra e sem trocar a peça. Com uma tinta para portas e móveis de acabamento fosco, a porta passa a conversar com o restante da decoração.</p>
<h3>Como escolher a cor da porta</h3>
<p>Para ampliar visualmente o espaço, prefira tons claros como Branco, Off White ou Cinza Neblina. Para criar um ponto focal elegante, aposte em Grafite, Preto, Azul Petróleo ou Verde Profundo. Se a ideia é um toque descontraído, cores como Turquesa e Azul Country trazem personalidade.</p>
<h3>Preparação faz toda a diferença</h3>
<p>A Tinta para Madeira dispensa fundo primer, mas a porta precisa estar firme, limpa e seca. Remova poeira e gordura (principalmente perto da maçaneta), retire ou proteja fechaduras e dobradiças e corrija partes soltas antes de começar.</p>
<h3>Acabamento fosco e base água</h3>
<p>O acabamento fosco disfarça reflexos e deixa a porta com aspecto contemporâneo. A fórmula à base de água torna a pintura mais prática para quem vai fazer o trabalho em casa.</p>
<p class="note">Indicação para portas expostas a sol e chuva não confirmada — para portas externas, consulte a embalagem.</p>
{btns("porta", "Quero renovar minha porta na Shopee", "Quero renovar minha porta no Mercado Livre")}
</div>
<div>
{banner("tinta-para-porta-de-madeira-aplicacao-direta", "Tinta para porta de madeira na cor Branco sendo aplicada com pincel, com destaque para aplicação direta em superfície limpa e seca")}
</div>
</div>
</section>

<section class="sec" id="pintar-madeira" aria-labelledby="t-pintar">
<div class="wrap">
<div class="head">
<span class="eyebrow">Criatividade</span>
<h2 id="t-pintar">Tinta para pintar madeira: criatividade para renovar seus móveis</h2>
<p class="lead">Escolher uma boa tinta para pintar madeira é o primeiro passo; o segundo é decidir qual história você quer contar com a cor. Afinal, qual a melhor tinta para pintar madeira? A que une praticidade, boa cobertura e a cor certa para o seu projeto. Com 31 opções de tinta para madeira colorida, inspire-se em combinações pensadas para diferentes estilos de decoração.</p>
</div>
<div class="styles">
{est}
</div>
</div>
</section>

<section class="sec sec--white" id="pintar-madeiras" aria-labelledby="t-madeiras">
<div class="wrap split">
<div>
<span class="eyebrow">Versatilidade</span>
<h2 id="t-madeiras">Tinta para pintar madeiras: versatilidade para diferentes projetos</h2>
<p>Cada peça de madeira tem sua própria história: madeira maciça de móveis antigos, peças de pinus usadas em artesanato e decoração, móveis planejados em MDF. Uma tinta para pintar madeiras de diferentes origens precisa ser prática e se adaptar a projetos grandes e pequenos — de um guarda-roupa inteiro a uma bandeja decorativa.</p>
<p>Com 31 cores, você pode pintar um móvel inteiro em uma única cor, criar contraste entre estrutura e gavetas ou destacar apenas detalhes, como pés, frisos e molduras.</p>
<h3>O que influencia o resultado</h3>
<ul class="ticks">
<li><strong>Tipo de madeira:</strong> madeiras mais porosas absorvem mais tinta do que superfícies lisas.</li>
<li><strong>Acabamento anterior:</strong> verniz, cera ou pintura antiga mudam a forma como a nova tinta adere.</li>
<li><strong>Preparação:</strong> uma superfície firme, limpa e seca é indispensável para um bom acabamento.</li>
<li><strong>Cor de origem:</strong> cobrir madeira escura com tons claros pode exigir mais demãos.</li>
</ul>
<p class="note">Os resultados podem variar conforme a peça. Em caso de dúvida, faça um teste em uma área pequena e discreta.</p>
</div>
<div>
{banner("tinta-para-madeira-branca-qualidade-para-renovar", "Lata de tinta para pintar madeiras da Criando Cores com rolinho de espuma, à base de água, acabamento fosco e pronta para uso")}
</div>
</div>
</section>

<section class="sec sec--sand" id="madeira-branca" aria-labelledby="t-branca">
<div class="wrap split split--rev">
<div>
<span class="eyebrow">Cor Branco</span>
<h2 id="t-branca">Tinta para madeira branca: elegância e luminosidade para seus ambientes</h2>
<p>O branco é atemporal. Uma tinta para madeira branca reflete mais luz, deixa os ambientes visualmente mais amplos e cria uma base neutra que combina com praticamente qualquer decoração. A cor Branco da Criando Cores é uma tinta branca fosca para madeira: luminosa, sem reflexos e fácil de combinar.</p>
<ul class="ticks">
<li><strong>Móveis brancos:</strong> cômodas, aparadores e criados-mudos ganham leveza.</li>
<li><strong>Portas brancas:</strong> um clássico que valoriza corredores e quartos.</li>
<li><strong>Armários brancos:</strong> cozinhas e lavanderias com sensação de limpeza e organização.</li>
<li><strong>Decoração minimalista e contemporânea:</strong> o branco fosco é protagonista sem chamar atenção demais.</li>
<li><strong>Combinação com elementos naturais:</strong> madeira crua, fibras, plantas e tons terrosos.</li>
</ul>
<p>Prefere um branco mais quente e aconchegante? Conheça também a cor Off White na <a href="#cores">galeria de cores</a>.</p>
{btns("madeira_branca", "Comprar a cor Branco na Shopee", "Comprar a cor Branco no Mercado Livre")}
</div>
<div>
{banner("tinta-para-madeira-branca-novo-visual", "Tinta para madeira branca de 1 litro com rolinho em ambiente com cômoda branca, piso de madeira e plantas")}
</div>
</div>
</section>

<section class="sec" id="cores" aria-labelledby="t-cores">
<div class="wrap">
<div class="head">
<span class="eyebrow">31 cores. Infinitas possibilidades</span>
<h2 id="t-cores">Tinta para Madeira: conheça nossas 31 cores</h2>
<p class="lead">Escolha sua cor e comece sua transformação. Toque em uma cor para ver a embalagem e use “Ampliar” para ver os detalhes.</p>
</div>
<div class="gal">
<div class="viewer" id="vitrine" data-sec="galeria_cores">
<button class="viewer__img" type="button" id="v-zoom" aria-label="Ampliar imagem da cor selecionada">
<img id="v-img" src="assets/images/cores/{c0['slug']}-560.webp" data-full="assets/images/cores/{c0['slug']}.webp" width="560" height="560" alt="{E(valt(c0))}" loading="lazy" decoding="async">
<span class="viewer__zoom" aria-hidden="true">{icon("zoom")}Ampliar</span>
</button>
<div class="viewer__info">
<span class="viewer__sw {swc(c0)}" id="v-sw" aria-hidden="true"></span>
<div><p class="viewer__name" id="v-nome">{c0['nome']}</p><p class="viewer__num" id="v-num">Cor 01 de 31 · Tinta para Madeira 1L</p></div>
</div>
<p class="sr-only" id="v-live" aria-live="polite"></p>
<p class="note">Ao abrir o marketplace, selecione a cor <strong data-cor-label>{c0['nome']}</strong> no anúncio.</p>
{btns("galeria_cores")}
</div>
<div>
<h3 class="sr-only">Lista das 31 cores da Tinta para Madeira</h3>
<ul class="colors" id="lista-cores">
{lista}
</ul>
</div>
</div>
<p class="note">As tonalidades apresentadas podem sofrer pequenas variações conforme a iluminação do ambiente e as configurações da tela. As amostras circulares são representações aproximadas extraídas das fotos das embalagens, não códigos de cor oficiais.</p>
</div>
<dialog class="lb" id="lightbox" aria-label="Imagem ampliada do produto">
<div class="lb__box">
<button class="lb__x" id="lb-x" type="button" aria-label="Fechar imagem ampliada">{icon("x")}</button>
<img id="lb-img" src="data:," width="1000" height="1000" alt="">
<p class="lb__cap" id="lb-cap"></p>
</div>
</dialog>
</section>

<section class="sec sec--dark" id="antes-e-depois" aria-labelledby="t-ba">
<div class="wrap">
<div class="head">
<span class="eyebrow">Transformação</span>
<h2 id="t-ba">Antes e depois: veja o poder de transformação da Tinta para Madeira</h2>
<p class="quote">O móvel continua sendo o mesmo. O ambiente ganha uma nova personalidade.</p>
<p class="lead">Arraste a barra (ou use as setas do teclado) para comparar. As imagens abaixo são <strong>ilustrações digitais</strong> que simulam a mudança de cor — fotos reais de projetos serão publicadas assim que houver registros autorizados.</p>
</div>
<div class="ba-tabs" role="tablist" aria-label="Escolha o projeto">
{"".join(tabs)}
</div>
<div class="ba" id="ba" data-proj="{p0[0]}">
<img id="ba-a" src="{ba_a}{p0[2]}-antes-ilustracao.svg" width="800" height="600" alt="{p0[4]}" loading="lazy" decoding="async">
<img id="ba-d" class="ba__after" src="{ba_a}{p0[2]}-depois-ilustracao.svg" width="800" height="600" alt="{p0[5]}" loading="lazy" decoding="async">
<span class="ba__lbl ba__lbl--a" aria-hidden="true">Antes</span>
<span class="ba__lbl ba__lbl--d" aria-hidden="true">Depois</span>
<span class="ba__tag" id="ba-tag">Ilustração · {p0[3]}</span>
<input type="range" min="0" max="100" value="50" step="1" aria-label="Comparar antes e depois: mova para revelar o resultado">
<span class="ba__line" aria-hidden="true"><span class="ba__knob">{icon("arrows")}</span></span>
</div>
<p class="ba-cap" id="ba-cap" aria-live="polite">{p0[6]}</p>
{btns("antes_e_depois", "Quero renovar meus móveis — Shopee", "Quero renovar meus móveis — Mercado Livre")}
</div>
</section>

<section class="sec" id="brinde" aria-labelledby="t-brinde">
<div class="wrap">
<div class="gift">
<div class="gift__media">
{banner("tinta-para-madeira-branca-1l-com-rolinho-de-5cm", "Embalagem de 1 litro da Tinta para Madeira na cor Branco acompanhada de rolinho de espuma de 5cm", "(min-width: 960px) 460px, calc(100vw - 80px)", "produto")}
<p class="seal"><span><b>Rolinho</b>de brinde</span></p>
</div>
<div>
<span class="eyebrow">Rolinho de brinde</span>
<h2 id="t-brinde">Compre sua Tinta para Madeira e ganhe um rolinho de espuma de 5cm</h2>
<p class="lead">Além de transformar seus móveis com a Tinta para Madeira da Criando Cores, você ainda recebe um rolinho de espuma de 5cm para facilitar a aplicação.</p>
<ul class="ticks">
<li>1 embalagem de tinta para madeira 1 litro, na cor de sua escolha.</li>
<li>1 rolinho de espuma de 5cm, ideal para gavetas, frisos, portas e móveis menores.</li>
<li>31 cores disponíveis para você escolher.</li>
</ul>
{btns("brinde", "Garanta sua tinta com rolinho de brinde", "Garanta no Mercado Livre")}
</div>
</div>
</div>
</section>

<section class="sec sec--white" id="como-aplicar" aria-labelledby="t-aplicar">
<div class="wrap">
<div class="head">
<span class="eyebrow">Passo a passo</span>
<h2 id="t-aplicar">Como aplicar a Tinta para Madeira?</h2>
<p class="lead">Quer saber como pintar madeira ou como pintar móveis antigos sem complicação? Siga este passo a passo e, principalmente, as instruções impressas na embalagem.</p>
</div>
<ol class="steps">
<li><h3>Prepare a superfície</h3><p>Certifique-se de que a superfície esteja limpa, seca, firme e livre de gordura, poeira ou resíduos que possam prejudicar a aderência. Remova puxadores e proteja o entorno.</p></li>
<li><h3>Prepare a tinta</h3><p>A tinta é pronta para uso: misture bem antes de aplicar para homogeneizar a cor. Não dilua sem orientação da embalagem.</p></li>
<li><h3>Faça a aplicação</h3><p>Use o rolinho de espuma de 5cm que acompanha o produto ou outra ferramenta indicada na embalagem. Aplique camadas finas e uniformes, sempre no mesmo sentido.</p></li>
<li><h3>Aguarde a secagem</h3><p>Respeite o intervalo entre demãos recomendado pelo fabricante antes de aplicar a camada seguinte.</p></li>
<li><h3>Finalize a transformação</h3><p>Respeite o período de cura antes de usar intensamente, apoiar objetos pesados ou limpar a superfície.</p></li>
</ol>
<div class="split mt-l">
<div>
<h3>Secagem não é o mesmo que cura</h3>
<p>A <strong>secagem</strong> acontece primeiro: é quando a tinta deixa de estar úmida ao toque e permite a próxima demão. A <strong>cura total</strong> leva mais tempo: é quando a película atinge sua resistência final. Um móvel seco ao toque ainda pode marcar se for usado intensamente antes da cura.</p>
<div class="callout"><p><strong>Importante:</strong> tempos de secagem, intervalo entre demãos, cura e rendimento devem ser consultados na embalagem do produto. Temperatura, umidade e espessura da camada influenciam esses prazos.</p></div>
</div>
<div>
{banner("como-pintar-madeira-prepare-para-pintar", "Como pintar madeira: limpe a superfície, deixe secar e misture a tinta antes de usar — madeira firme, limpa e seca")}
</div>
</div>
</div>
</section>

<section class="sec" id="ficha-tecnica" aria-labelledby="t-ficha">
<div class="wrap">
<div class="head">
<span class="eyebrow">Ficha técnica</span>
<h2 id="t-ficha">Características técnicas da Tinta para Madeira</h2>
</div>
<div class="tbl-wrap">
<table>
<caption class="sr-only">Características da Tinta para Madeira Criando Cores</caption>
<tbody>
<tr><th scope="row">Marca</th><td>Criando Cores</td></tr>
<tr><th scope="row">Produto</th><td>Tinta para Madeira</td></tr>
<tr><th scope="row">Volume</th><td>1 litro</td></tr>
<tr><th scope="row">Base</th><td>Água</td></tr>
<tr><th scope="row">Acabamento</th><td>Fosco</td></tr>
<tr><th scope="row">Cobertura</th><td>Alta cobertura</td></tr>
<tr><th scope="row">Quantidade de cores</th><td>31 cores</td></tr>
<tr><th scope="row">Superfícies indicadas</th><td>Móveis e portas de madeira e superfícies de MDF</td></tr>
<tr><th scope="row">Fundo primer</th><td>Não requer (selo da embalagem)</td></tr>
<tr><th scope="row">Preparação da superfície</th><td>Madeira firme, limpa e seca</td></tr>
<tr><th scope="row">Preparo da tinta</th><td>Pronta para uso — misturar antes de usar</td></tr>
<tr><th scope="row">Brinde</th><td>1 rolinho de espuma de 5cm</td></tr>
</tbody>
</table>
</div>
<p class="note mt">Rendimento, tempos de secagem e cura e número de demãos: consulte a embalagem do produto.</p>
</div>
</section>

<section class="sec sec--white" id="renovar-ou-comprar" aria-labelledby="t-cmp">
<div class="wrap">
<div class="head">
<span class="eyebrow">Renovar ou trocar?</span>
<h2 id="t-cmp">Renovar um móvel ou comprar um novo?</h2>
<p class="lead">Renove seus móveis sem precisar trocar tudo. Com uma boa tinta para pintar móveis, renovar pode ser a escolha mais inteligente para muitos projetos.</p>
</div>
<div class="tbl-wrap">
<table class="cmp">
<caption class="sr-only">Comparativo entre renovar um móvel com tinta e comprar um móvel novo</caption>
<thead><tr><th scope="col">Aspecto</th><th scope="col">Renovar com Tinta para Madeira</th><th scope="col">Comprar um móvel novo</th></tr></thead>
<tbody>
<tr><td>Aproveitamento</td><td>Mantém peças com estrutura firme e valor afetivo</td><td>A peça antiga precisa de um novo destino</td></tr>
<tr><td>Personalização</td><td>Você define a cor e os detalhes</td><td>Limitada às opções disponíveis no mercado</td></tr>
<tr><td>Escolha das cores</td><td>31 cores para combinar ou contrastar</td><td>Depende do catálogo de cada loja</td></tr>
<tr><td>Decoração</td><td>Atualiza o ambiente mantendo móveis conhecidos</td><td>Exige escolher, transportar e montar uma peça nova</td></tr>
<tr><td>Economia</td><td>Potencial de economia: o investimento é na tinta e no seu tempo</td><td>Valor de um móvel completo, frete e montagem</td></tr>
<tr><td>Descarte</td><td>Contribui para reduzir o descarte de móveis</td><td>Gera um móvel antigo para descartar ou doar</td></tr>
</tbody>
</table>
</div>
</div>
</section>

<section class="sec" id="duvidas" aria-labelledby="t-faq">
<div class="wrap">
<div class="head head--c">
<span class="eyebrow">Dúvidas</span>
<h2 id="t-faq">Perguntas frequentes sobre Tinta para Madeira</h2>
<p class="lead">Respostas diretas para as dúvidas mais comuns antes de pintar.</p>
</div>
<div class="faq" data-sec="faq">
{faq}
</div>
</div>
</section>

<section class="sec sec--sand" id="comprar" aria-labelledby="t-final">
<div class="wrap final">
<div>
<span class="eyebrow">Escolha sua cor</span>
<h2 id="t-final">Sua próxima transformação começa com a escolha de uma cor</h2>
<p class="lead">Renove seus móveis, personalize seus ambientes e descubra novas possibilidades com a Tinta para Madeira da Criando Cores. Escolha entre 31 cores e receba um rolinho de espuma de 5cm de brinde.</p>
{btns("cta_final", "COMPRAR NA SHOPEE", "COMPRAR NO MERCADO LIVRE", " btn--lg", "btns btns--full")}
<p class="btn-note">Preços, estoque, frete, formas de pagamento e prazos de entrega podem variar conforme o marketplace escolhido.</p>
</div>
<div>
<img src="{pb}-560.webp" srcset="{pb}-560.webp 560w, {pb}.webp 1000w" sizes="(min-width: 960px) 460px, calc(100vw - 40px)" width="560" height="560" alt="Tinta para madeira branca Criando Cores com rolinho de espuma de 5cm" loading="lazy" decoding="async">
</div>
</div>
</section>

</main>
"""


# --------------------------------------------------------------------------- páginas legais
PRIVACIDADE = """
<p class="note">Última atualização: @@DATA@@</p>
<p>Esta Política de Privacidade explica como o site <strong>tintaparamadeira.com.br</strong> (“site”), site oficial da Tinta para Madeira da <strong>Criando Cores</strong>, trata informações de quem o visita, em conformidade com a Lei Geral de Proteção de Dados Pessoais (Lei nº 13.709/2018 – LGPD).</p>
<h2>1. Natureza do site</h2>
<p>Este é o site oficial da Tinta para Madeira, mantido pela Criando Cores, responsável pelo tratamento das informações descritas nesta política. O site apresenta o produto e não possui carrinho, cadastro, área de login nem formulários. As compras são concluídas nos marketplaces Shopee e Mercado Livre.</p>
<h2>2. Dados que coletamos</h2>
<p>O site não solicita nem armazena dados pessoais como nome, e-mail, telefone, CPF ou endereço. Não utilizamos cookies próprios.</p>
<p>A infraestrutura de hospedagem e entrega de conteúdo pode registrar, de forma automática e temporária, dados técnicos de acesso (como endereço IP, data e hora, navegador e página acessada) para fins de segurança, prevenção de abusos e funcionamento do serviço, conforme as políticas do respectivo provedor.</p>
<h2>3. Ferramentas de medição</h2>
<p>Atualmente, o site não carrega ferramentas de análise ou de publicidade de terceiros. Caso ferramentas como Google Analytics ou Google Tag Manager venham a ser utilizadas, esta política será atualizada e, quando exigido, o seu consentimento será solicitado antes da coleta.</p>
<h2>4. Links para marketplaces</h2>
<p>Os botões de compra direcionam para os anúncios da Tinta para Madeira na Shopee e no Mercado Livre. Ao acessar esses sites, você passa a estar sujeito às políticas de privacidade e aos termos de cada marketplace, que podem coletar dados conforme suas próprias regras.</p>
<h2>5. Seus direitos</h2>
<p>A LGPD garante a você direitos como confirmação de tratamento, acesso, correção e eliminação de dados. Como o site não coleta dados pessoais diretamente, solicitações sobre pedidos, pagamentos e entregas devem ser feitas pelo canal de atendimento do marketplace onde a compra foi realizada.</p>
<h2>6. Alterações</h2>
<p>Esta política pode ser atualizada a qualquer momento para refletir mudanças no site ou na legislação. A data da última atualização está indicada no topo desta página.</p>
<p><a href="/">Voltar para a página inicial</a></p>
"""

TERMOS = """
<p class="note">Última atualização: @@DATA@@</p>
<p>Ao acessar o site <strong>tintaparamadeira.com.br</strong> (“site”), você concorda com estes Termos de Uso.</p>
<h2>1. Finalidade</h2>
<p>Este é o site oficial da Tinta para Madeira, mantido pela Criando Cores. Ele apresenta características, cores e orientações gerais de uso do produto e direciona para a compra nos marketplaces.</p>
<h2>2. Onde a compra acontece</h2>
<p>O site não possui carrinho nem processa pagamentos. As compras são concluídas na Shopee ou no Mercado Livre, que definem as condições de pagamento, frete, prazos de entrega, trocas e devoluções conforme suas próprias políticas. Preços e estoque podem variar entre os marketplaces.</p>
<h2>3. Links de compra</h2>
<p>Os botões de compra levam aos anúncios da Tinta para Madeira na Shopee e no Mercado Livre por meio de links comerciais rastreáveis.</p>
<h2>4. Informações sobre o produto</h2>
<p>As informações são apresentadas de boa-fé. Em caso de divergência, prevalecem as instruções impressas na embalagem do produto. As cores exibidas na tela são aproximadas e podem variar conforme a iluminação e as configurações do dispositivo. Ilustrações de antes e depois identificadas como tal são simulações digitais.</p>
<h2>5. Propriedade intelectual</h2>
<p>Textos, layout e ilustrações deste site são protegidos por direitos autorais. A marca Criando Cores, o nome e as imagens do produto pertencem à Criando Cores. Shopee e Mercado Livre são marcas de seus respectivos titulares. É proibida a reprodução do conteúdo sem autorização.</p>
<h2>6. Limitação de responsabilidade</h2>
<p>Para um bom resultado, siga as instruções da embalagem. A Criando Cores não se responsabiliza por resultados de aplicações feitas em desacordo com essas instruções, nem por indisponibilidade temporária dos sites dos marketplaces.</p>
<h2>7. Alterações</h2>
<p>Estes termos podem ser alterados a qualquer momento. Recomendamos a consulta periódica desta página.</p>
<p><a href="/">Voltar para a página inicial</a></p>
"""

NAO_ENCONTRADA = """
<p class="lead">Não encontramos a página que você procura. Ela pode ter sido removida ou o endereço pode estar incorreto.</p>
<p>Que tal conhecer as 31 cores da Tinta para Madeira e começar a renovar seus móveis?</p>
<div class="btns"><a class="btn btn--ghost" href="/">Ir para a página inicial</a><a class="btn btn--ghost" href="/#cores">Ver as 31 cores</a></div>
"""
