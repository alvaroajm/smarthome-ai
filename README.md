# SmartHome-AI

Site estático sobre casa inteligente local e código aberto — Home Assistant, ESPHome, ESP32,
Zigbee2MQTT, ZHA, Matter over Thread, Matter over Wi-Fi, Apple HomeKit, Scrypted, Raspberry Pi e mini-PCs.

**Produção:** https://smarthome-ai.com · https://www.smarthome-ai.com
**Pré-visualização Cloudflare:** https://smarthome-ai.pages.dev
**Repositório:** https://github.com/alvaroajm/smarthome-ai

Cada push em `main` publica a pasta versionada `dist/` pelo GitHub Actions.
Edite o conteúdo, execute `python3 build.py` e `python3 scripts/check.py` e inclua os arquivos gerados no commit.

---

## Como funciona

```
content/*.md      → conteúdo (Markdown com cabeçalho de metadados)
templates/*.html  → layout (base, home, artigo)
static/           → CSS, JS e imagens
build.py          → gerador: lê o conteúdo, aplica os templates e escreve dist/
serve.py          → servidor local de pré-visualização
scripts/          → utilitários (verificação e criação de artigos)
dist/             → SITE GERADO — pasta publicada pelo GitHub Pages
```

Sem frameworks, sem Node.js e com **uma única dependência** (`Markdown`).

## Uso no dia a dia

```bash
# 1. dependência (uma vez)
pip3 install -r requirements.txt

# 2. gerar o site
python3 build.py            # ou: python3 build.py --clean

# 3. pré-visualizar em http://localhost:8000
python3 serve.py            # python3 serve.py --watch regera a cada requisição

# 4. verificar links internos e templates
python3 scripts/check.py

# 5. criar um novo guia
python3 scripts/novo-artigo.py "Como integrar meu ar-condicionado"
```

### Cabeçalho de um artigo

```yaml
---
title: Título do guia
slug: url-do-guia          # vira /url-do-guia/
description: Frase usada no card, no Google e nas redes sociais.
category: Protocolos
icon: mesh                 # hub, chip, mesh, thread, apple, camera, server, rocket, help, wifi, book
order: 5                   # ordem na listagem
featured: true             # aparece como card na home
section: artigo            # "artigo" (entra na lista) ou "pagina"
reading: 10 min de leitura
date: 2026-09-21
tags: [Zigbee, MQTT]
---
```

Recursos de escrita disponíveis: tabelas, blocos de código com botão de copiar, sumário automático
(gerado dos `##`) e caixas de destaque:

```markdown
!!! dica "Título"
    Texto da dica.      (variantes: nota, atencao)
```

---

## Publicação

O fluxo `.github/workflows/pages.yml` verifica os links, prepara os caminhos antigos e envia apenas `dist/` ao GitHub Pages. O fluxo Build testa a geração em separado. O domínio configurado no GitHub Pages é `smarthome-ai.com`. A Cloudflare gerencia o DNS dos dois nomes em modo Somente DNS, com destino `alvaroajm.github.io`.

A preparação roda somente no ambiente de publicação. Não execute `scripts/prepare_pages.py` diretamente na cópia de trabalho, pois ele modifica `dist/`. Os caminhos antigos de páginas usam redirecionamento HTML e as imagens antigas recebem cópias dos arquivos atuais. O GitHub Pages não processa `_headers` nem `_redirects`. O projeto Cloudflare Pages continua servindo a pré-visualização independente.

## IndexNow (Bing, Yandex, Seznam)

A chave fica em `static/98575e0ecd5320e9a56c0a1e956b825d.txt` e é publicada em `https://smarthome-ai.com/98575e0ecd5320e9a56c0a1e956b825d.txt`.
Para avisar os buscadores depois de publicar novidades:

```bash
curl -X POST https://api.indexnow.org/indexnow \
  -H 'Content-Type: application/json' \
  -d '{"host":"smarthome-ai.com","key":"98575e0ecd5320e9a56c0a1e956b825d",
       "keyLocation":"https://smarthome-ai.com/98575e0ecd5320e9a56c0a1e956b825d.txt",
       "urlList":["https://smarthome-ai.com/","https://smarthome-ai.com/instalar-haos/"]}'
```

O Google não usa IndexNow — para ele, use o Search Console.

## Licença

Código do gerador: MIT. Conteúdo dos artigos: © SmartHome-AI.

## Redesign visual (setembro de 2026)

As homes PT/EN incluem uma sala SVG interativa, um catálogo de 12 tipos de dispositivos,
cinco fotografias de produtos com crédito e 20 links filtráveis. A planta 3D tem 16 zonas de iluminação, cenas e controles por clique, toque e teclado. É uma simulação visual local; não controla dispositivos reais.
As zonas e os controles da planta estão em `connected_home.py`, com estado persistente em PT/EN.
O conteúdo dos demais componentes está em `visual_content.py`; os layouts estão em `templates/home.*.html`.
Ilustrações dos gadgets: `python3 scripts/draw-devices.py`. Fontes, autoria e licenças: `docs-assets.md`.
Ícones oficiais dos projetos: `brand_icons.py` aplica as marcas aos links durante o build;
arquivos originais e fontes em `static/img/brands/`. Nomes acessíveis e destinos são mantidos em PT/EN.

Newsreader e Inter são servidas localmente. O tema claro é o padrão; uma preferência anterior
é mantida. Busca com foco contido no diálogo, fechamento por botão/Esc e navegação por teclado.
Todas as cartas e links estão no HTML, inclusive sem JavaScript.

## Trilha para iniciantes

A home bilíngue usa `beginner_content.py`. Os guias Markdown com `level: basico` aparecem primeiro na biblioteca e têm navegação sequencial própria. Guias com `level: avancado` ficam no aprofundamento. O roteiro começa em `/instalacao/` e concentra a instalação em HAOS, com ZBT-2 e ZHA para Zigbee.

As telas oficiais estão em `static/img/ha-guide/`, com fontes e créditos próprios. Não aplique a licença do código do site automaticamente a essas imagens.
