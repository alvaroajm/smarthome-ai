"""Beginner hardware comparison: what each option needs, without price quotes."""
from html import escape

GREEN = 'https://www.home-assistant.io/green/'
PI = 'https://www.raspberrypi.com/products/raspberry-pi-5/'
INTEL = 'https://www.intel.com/content/www/us/en/products/sku/241636/intel-processor-n150-6m-cache-up-to-3-60-ghz/specifications.html'

def hardware_section(lang='pt'):
    en = lang == 'en'
    def t(pt, eng): return eng if en else pt
    def a(url, label): return f'<a class="ext" href="{escape(url, quote=True)}" target="_blank" rel="noopener">{label}</a>'
    cards = [
        dict(id='green', name='Home Assistant Green', tag=t('Mais simples para começar', 'Easiest first step'),
             image='/static/img/hardware/green.webp', width=800, height=533,
             photo=a(GREEN, t('Foto oficial · Home Assistant Green', 'Official photo · Home Assistant Green')),
             specs='4 GB RAM · 32 GB eMMC',
             pro=t('HAOS já instalado, silencioso e econômico. Basta conectar a energia e o cabo de rede.', 'HAOS preinstalled, silent and energy efficient. Just connect power and Ethernet.'),
             con=t('Memória e armazenamento internos fixos. Menos indicado para gravação de câmeras e tarefas pesadas.', 'Fixed internal memory and storage. Less suited to camera recording and demanding tasks.'),
             price=t('A central pronta e o ZBT-2', 'The hub itself and a ZBT-2'), basis=t('Some frete e impostos.', 'Add shipping and taxes.')),
        dict(id='pi5', name='Raspberry Pi 5', tag=t('Para quem gosta de montar', 'For hands-on beginners'),
             image='/static/img/devices/raspberry-pi-5-case.jpg', width=800, height=535,
             photo=a('https://www.raspberrypi.com/news/m-2-hat-compact-on-sale-now-at-15/', t('Foto oficial · Pi 5 com case e M.2 HAT', 'Official photo · Pi 5 with case and M.2 HAT')),
             specs='8 GB RAM · SSD NVMe 500 GB / 1 TB',
             pro=t('Compacto, com boa comunidade e desempenho para automações. O SSD oferece mais espaço e resistência a gravações que um cartão comum.', 'Compact, well documented and capable of home automation. An SSD provides more space and write endurance than a basic memory card.'),
             con=t('Some fonte adequada, cooler, case e adaptador M.2 HAT. Montagem e inicialização pelo NVMe exigem preparação; o kit pode custar tanto quanto um mini-PC.', 'Add a suitable power supply, cooling, case and M.2 HAT adapter. Assembly and NVMe boot need preparation; a full kit can cost as much as a mini PC.'),
             price=t('O kit completo e o ZBT-2', 'The full kit and a ZBT-2'), basis=t('Placa, SSD, case, cooler, fonte e adaptador M.2.', 'Board, SSD, case, cooler, power supply and M.2 adapter.')),
        dict(id='n150', name='Mini-PC Intel N150', tag=t('Equilíbrio para o HAOS', 'A balanced HAOS choice'),
             image='/static/img/hardware/n150.webp', width=800, height=800,
             photo=a('https://www.gmktec.com/products/nucbox-g3-plus-enhanced-performance-mini-pc-with-intel-n150-processor', t('Exemplo da categoria · GMKtec G3 Plus', 'Category example · GMKtec G3 Plus')),
             specs=t('16 GB RAM · SSD/NVMe 500 GB ou 1 TB', '16 GB RAM · 500 GB or 1 TB SSD/NVMe'),
             pro=t('Bom equilíbrio entre desempenho, tamanho e consumo. Tem folga para HAOS, ZHA e vários Apps.', 'Balances performance, size and power use. Has room for HAOS, ZHA and several Apps.'),
             con=t('Exige instalar o HAOS. Para 32 GB, compre apenas um modelo com suporte confirmado pelo fabricante: a especificação da Intel é de até 16 GB.', 'Requires HAOS installation. Choose 32 GB only when the PC manufacturer confirms support: Intel specifies up to 16 GB.'),
             price=t('Mini-PC com 16 GB e SSD, mais o ZBT-2', 'Mini PC with 16 GB and an SSD, plus a ZBT-2'), basis=t('Confira se a RAM e o SSD já vêm instalados.', 'Check that RAM and SSD come installed.')),
        dict(id='ryzen5', name='Mini-PC Ryzen 5', tag=t('Mais espaço para crescer', 'Room to grow'),
             image='/static/img/hardware/ryzen5.webp', width=800, height=800,
             photo=a('https://www.bee-link.com/products/beelink-eqr5', t('Exemplo da categoria · Beelink EQR5', 'Category example · Beelink EQR5')),
             specs=t('16 ou 32 GB RAM · SSD/NVMe 500 GB ou 1 TB', '16 or 32 GB RAM · 500 GB or 1 TB SSD/NVMe'),
             pro=t('Boa margem para mais Apps e tarefas simultâneas. Muitos modelos permitem ampliar RAM e SSD.', 'Headroom for more Apps and simultaneous tasks. Many models allow RAM and SSD upgrades.'),
             con=t('Pode consumir mais e ter ventoinha audível. A geração do Ryzen importa: nem todo Ryzen 5 é recente ou permite expansão.', 'May use more power and have an audible fan. CPU generation matters: not every Ryzen 5 is recent or upgradeable.'),
             price=t('Mini-PC com RAM e SSD, mais o ZBT-2', 'Mini PC with RAM and an SSD, plus a ZBT-2'), basis=t('Confirme a geração do processador.', 'Confirm the processor generation.')),
        dict(id='ryzen7', name='Mini-PC Ryzen 7', tag=t('Para planos mais exigentes', 'For more demanding plans'),
             image='/static/img/hardware/ryzen7.webp', width=800, height=800,
             photo=a('https://www.bee-link.com/products/beelink-eqr7', t('Exemplo da categoria · Beelink EQR7', 'Category example · Beelink EQR7')),
             specs=t('16 ou 32 GB RAM · SSD/NVMe 500 GB ou 1 TB', '16 or 32 GB RAM · 500 GB or 1 TB SSD/NVMe'),
             pro=t('Modelos recentes oferecem bastante desempenho para crescer. Faz sentido se já houver planos concretos para tarefas mais pesadas.', 'Recent models offer plenty of performance to grow into. Makes sense when you already have specific plans for demanding workloads.'),
             con=t('Custo maior e potência desnecessária para começar com ZHA. Consumo, calor e ruído variam muito entre modelos.', 'Higher cost and more performance than basic ZHA needs. Power use, heat and noise vary widely by model.'),
             price=t('Mini-PC com RAM e SSD, mais o ZBT-2', 'Mini PC with RAM and an SSD, plus a ZBT-2'), basis=t('Compare consumo, ruído e garantia.', 'Compare power use, noise and warranty.')),
    ]
    out = [f'''<section class="wrap section lesson-divider" aria-labelledby="hardware-haos">
<header class="section-head"><p class="eyebrow">04 / {t('Um passo de cada vez','One step at a time')}</p>
<h2 id="hardware-haos">{t('Escolha a central da sua casa.','Choose your home’s hub.')}</h2>
<p>{t('O HAOS precisa de um computador ligado em casa. Estas são as opções: do Green pronto para usar aos mini-PCs com mais capacidade.','HAOS needs an always-on computer at home. Choose from the ready-to-use Green to more capable mini PCs.')}</p></header>
<p class="hardware-intro">{t('Para começar sem complicação, escolha o Green. Para ter mais folga, considere um N150 com 16 GB.','For an easy start, choose Green. For more headroom, consider an N150 with 16 GB.')}</p>
<div class="ha-hardware-grid">''']
    for c in cards:
        out.append(f'''<article class="ha-hardware-card hardware-{c['id']}">
<figure><div class="hardware-photo"><img src="{c['image']}" width="{c['width']}" height="{c['height']}" alt="{escape(c['name'])}: {t('foto do equipamento','device photo')}" loading="lazy" decoding="async"></div><figcaption>{c['photo']}</figcaption></figure>
<div class="hardware-copy"><p class="eyebrow">{c['tag']}</p><h3>{c['name']}</h3><p class="hardware-specs">{c['specs']}</p>
<dl><dt>{t('Vantagens','Advantages')}</dt><dd>{c['pro']}</dd><dt>{t('Desvantagens','Trade-offs')}</dt><dd>{c['con']}</dd></dl>
<div class="hardware-price"><span>{t('O que entra na conta','What to budget for')}</span><strong>{c['price']}</strong><small>{c['basis']}</small></div></div></article>''')
    out.append(f'''<aside class="hardware-decision"><p class="eyebrow">{t('Escolha sem exagerar','Keep it simple')}</p><h3>{t('Você não precisa do mais potente.','You don’t need the fastest one.')}</h3>
<p>{t('16 GB e 500/512 GB já dão bastante margem para começar em um mini-PC. 32 GB e 1 TB são opções para expansão, não requisitos do HAOS.','16 GB and 500/512 GB provide plenty of room for a first mini PC. 32 GB and 1 TB are expansion options, not HAOS requirements.')}</p>
<p>{t('Em todos eles, reserve o ZBT-2 à parte para nossa rede Zigbee. Use cabo de rede e mantenha backups fora da central.','For all these options, budget separately for ZBT-2 for our Zigbee network. Use Ethernet and keep backups outside the hub.')}</p>
<p>{t('Nos mini-PCs, confira suporte a UEFI e compatibilidade da rede. Instalar HAOS diretamente no disco apaga o sistema anterior.','For mini PCs, check UEFI and network compatibility. Installing HAOS directly on the disk erases the existing system.')}</p>
{a('https://www.home-assistant.io/installation/generic-x86-64/',t('Instalação oficial para mini-PC','Official mini PC installation'))}</aside></div>
<details class="hardware-references"><summary>{t('Como comparar o custo e onde ver as especificações','How to compare cost and where to find specifications')}</summary>
<p>{t('Compare o conjunto pronto para ligar, com frete, impostos, garantia e forma de pagamento. Confirme RAM, tipo de SSD e possibilidade de expansão no modelo exato. Os preços mudam com frequência, por isso esta página não lista valores.','Compare the complete, ready-to-run set, including shipping, taxes, warranty and payment method. Confirm RAM, SSD type and upgrade options on the exact model. Prices change often, so this page does not list them.')}</p>
<p>{t('Especificações','Specifications')}: {a(GREEN,'Green')} · {a(PI,'Raspberry Pi 5')} · {a(INTEL,'Intel N150')}. <a href="/static/img/hardware/README.md">{t('Sobre os diagramas','About the diagrams')}</a>.</p></details></section>''')
    return '\n'.join(out)
