---
title: Instalar HAOS no mini-PC x86-64, passo a passo
slug: instalar-mini-pc
description: Pendrive, BIOS UEFI e gravação do HAOS no SSD interno de um mini-PC Intel ou AMD.
category: Instalação guiada
icon: book
order: 3
featured: false
level: basico
reading: 15 min de leitura
date: 2026-09-22
updated: 2026-12-23
tags: [Home Assistant]
---

Vamos transformar um **mini-PC Intel ou AMD de 64 bits** em uma central dedicada ao Home Assistant OS. O procedimento serve a máquinas compatíveis, como modelos N150 e Ryzen; confira o hardware específico antes de comprar.

Usaremos um pendrive com **Ubuntu em modo de teste**, apenas para gravar o HAOS no SSD interno. Depois, o pendrive sai e o mini-PC inicia direto no Home Assistant. Tudo pelas telas.

[← Escolher outro equipamento](/instalar-haos/)

<aside class="install-note"><strong>Antes de começar:</strong> este procedimento substitui o Windows/Linux do mini-PC e apaga o disco escolhido. Copie seus arquivos, guarde chaves de recuperação e tenha o backup fora dele. Use uma máquina dedicada. O Mac/PC usado para preparar o pendrive não será formatado: confira sempre o disco de destino.</aside>

## 1. Separe equipamentos e confira compatibilidade

- Mini-PC **x86-64 (Intel ou AMD)** com inicialização **UEFI**. Este guia não é para mini-PC ARM.
- RAM e SSD já instalados. Para nossas sugestões de hardware, 16 GB e SSD/NVMe de 500/512 GB ou 1 TB são um bom ponto de partida; não são requisitos mínimos do HAOS.
- SSD com setores lógicos de **512 bytes (512n/512e)**. Unidades exclusivamente **4Kn** não servem para iniciar esta imagem do HAOS; confira a ficha do fabricante.
- Pendrive vazio de **16 GB ou mais** e um Mac/PC para prepará-lo.
- Monitor, teclado e mouse conectados ao mini-PC durante a instalação.
- Cabo Ethernet, roteador com internet, fonte do mini-PC e o ZBT-2 para a etapa Zigbee.

Se o mini-PC tiver mais de um disco, identifique de antemão o que receberá HAOS. Desconecte mídias externas que não serão usadas.

## 2. Baixe os arquivos oficiais

| Download | Onde usar |
|---|---|
| [Ubuntu Desktop LTS — Intel/AMD 64 bits](https://ubuntu.com/download/desktop) | Baixe a imagem **ISO amd64**, para preparar o pendrive. Mesmo que seu Mac seja Apple Silicon, o destino é o mini-PC Intel/AMD. |
| [balenaEtcher para macOS ou Windows](https://etcher.balena.io/) | No computador auxiliar, grava a ISO do Ubuntu no pendrive. Escolha o aplicativo compatível com esse computador. |
| [HAOS Generic x86-64 — 18.3](https://github.com/home-assistant/operating-system/releases/download/18.3/haos_generic-x86-64-18.3.img.xz) | Baixe **dentro do Ubuntu temporário**, na etapa 5; ele será gravado no SSD interno. |
| [Instalação oficial Generic x86-64](https://www.home-assistant.io/installation/generic-x86-64/) | Referência e link para a versão estável mais recente do HAOS. |

A imagem 18.3 é a versão consultada em 22/09/2026. Se a documentação oficial indicar uma estável mais recente, use-a. O nome do arquivo precisa conter **generic-x86-64**, não Raspberry Pi, VDI, VMDK ou QCOW2.

Os diagramas resumem a sequência, e os nomes dos botões estão no texto. Baixe sempre a imagem atual indicada acima.

## 3. Prepare o pendrive no Mac ou PC

1. Instale e abra o **balenaEtcher** oficial. No Mac, siga o instalador ou arraste o aplicativo para Aplicativos; no Windows, conclua o instalador baixado.
2. Conecte o pendrive. Em **Flash from file**, escolha a **ISO do Ubuntu**.
3. Em **Select target**, marque **o pendrive**, conferindo nome e capacidade. Não selecione o SSD do seu computador.
4. Clique em **Flash!**, confirme a gravação e espere a validação. **Todo o pendrive será apagado.**
5. Ejete o pendrive. Se aparecer uma solicitação para formatá-lo, cancele.

<figure class="install-figure"><a href="/static/img/install/etcher-file.png" target="_blank" rel="noopener" aria-label="Ampliar: Etcher: escolha Flash from file. Nesta etapa, use a ISO do Ubuntu, embora a tela oficial exemplifique uma imagem do HAOS."><img src="/static/img/install/etcher-file.png" width="802" height="519" alt="Etcher: escolha Flash from file. Nesta etapa, use a ISO do Ubuntu, embora a tela oficial exemplifique uma imagem do HAOS." loading="lazy" decoding="async"></a><figcaption>Etcher: escolha Flash from file. Nesta etapa, use a ISO do Ubuntu, embora a tela oficial exemplifique uma imagem do HAOS. <a class="ext" href="https://www.home-assistant.io/installation/generic-x86-64/" target="_blank" rel="noopener">Fonte oficial</a> · Toque para ampliar.</figcaption></figure>

<figure class="install-figure"><a href="/static/img/install/etcher-target.png" target="_blank" rel="noopener" aria-label="Ampliar: Confira o destino antes de gravar. Aqui deve ser o pendrive, não o disco do Mac/PC."><img src="/static/img/install/etcher-target.png" width="802" height="519" alt="Confira o destino antes de gravar. Aqui deve ser o pendrive, não o disco do Mac/PC." loading="lazy" decoding="async"></a><figcaption>Confira o destino antes de gravar. Aqui deve ser o pendrive, não o disco do Mac/PC. <a class="ext" href="https://www.home-assistant.io/installation/generic-x86-64/" target="_blank" rel="noopener">Fonte oficial</a> · Toque para ampliar.</figcaption></figure>

## 4. Prepare o mini-PC e abra o Ubuntu temporário

1. Conecte monitor, teclado, mouse, Ethernet e o pendrive ao mini-PC.
2. Ligue-o e abra a configuração **BIOS/UEFI**. As teclas mais comuns são **F2** ou **Del**, mas use a indicada pelo fabricante.
3. Selecione inicialização **UEFI**. Desative **Secure Boot**, conforme exige o HAOS. Se houver modo Legacy/CSM, prefira UEFI. Não altere opções sem relação com a instalação.
4. Salve e reinicie. Abra o menu de boot — muitas máquinas usam F10, F11 ou F12 — e escolha a entrada **UEFI do pendrive**.
5. No Ubuntu, selecione **Try Ubuntu / Experimentar Ubuntu**, depois que o menu inicial abrir. **Não escolha instalar o Ubuntu no SSD.**
6. Aguarde a área de trabalho. Abra o navegador e confirme a conexão com a internet.

<figure class="install-figure"><a href="/static/img/install/uefi.jpg" target="_blank" rel="noopener" aria-label="Ampliar: Exemplo de Intel NUC: inicialização UEFI habilitada."><img src="/static/img/install/uefi.jpg" width="1280" height="720" alt="Exemplo de Intel NUC: inicialização UEFI habilitada." loading="lazy" decoding="async"></a><figcaption>Exemplo de Intel NUC: inicialização UEFI habilitada. <a class="ext" href="https://www.home-assistant.io/installation/generic-x86-64/" target="_blank" rel="noopener">Fonte oficial</a> · Toque para ampliar.</figcaption></figure>

Os menus da BIOS mudam conforme o fabricante. Consulte o manual do seu mini-PC para achar cada opção.

## 5. Baixe o HAOS dentro do Ubuntu

No navegador do Ubuntu, abra este guia ou a [página oficial x86-64](https://www.home-assistant.io/installation/generic-x86-64/) e baixe a imagem **haos_generic-x86-64-…img.xz**. Aguarde o download terminar na pasta **Downloads**.

O arquivo **.img.xz** é uma imagem de disco comprimida. O aplicativo **Discos** pode restaurá-la diretamente. Não precisa instalar o Home Assistant por cima do Ubuntu e não basta copiar o arquivo para o SSD.

## 6. Grave no SSD interno pelo aplicativo Discos

1. Abra **Mostrar aplicativos / Show Applications**, pesquise **Discos / Disks** e inicie o programa.
2. Na coluna da esquerda, selecione **o SSD interno do mini-PC**. Confira modelo e capacidade. Não escolha o pendrive de onde o Ubuntu está rodando.
3. No menu de três pontos, escolha **Restaurar imagem de disco / Restore Disk Image**.
4. Selecione o arquivo **haos_generic-x86-64-…img.xz** que terminou de baixar.
5. Revise a origem e o destino. Clique em **Iniciar restauração / Start Restoring** e confirme em **Restaurar / Restore**. Esta é a etapa que apaga o sistema anterior do SSD.
6. Aguarde a operação terminar sem erros. Não retire energia ou o pendrive durante a gravação.

<figure class="install-figure"><a href="/static/img/install/disks-restore.png" target="_blank" rel="noopener" aria-label="Ampliar: Discos: selecione o SSD interno à esquerda e Restaurar imagem de disco no menu."><img src="/static/img/install/disks-restore.png" width="952" height="652" alt="Discos: selecione o SSD interno à esquerda e Restaurar imagem de disco no menu." loading="lazy" decoding="async"></a><figcaption>Discos: selecione o SSD interno à esquerda e Restaurar imagem de disco no menu. <a class="ext" href="https://www.home-assistant.io/installation/generic-x86-64/" target="_blank" rel="noopener">Fonte oficial</a> · Toque para ampliar.</figcaption></figure>

**Disco ocupado / erro ao desmontar?** Confira se está usando **Experimentar Ubuntu a partir do pendrive**. Se instalou ou iniciou Ubuntu pelo SSD interno, reinicie pelo pendrive e escolha o modo de teste. Se uma antiga partição **Swap** estiver ativa no SSD, selecione somente essa partição no aplicativo Discos e use o botão de parar para desativá-la antes de restaurar. Não force a gravação em um disco que está executando o sistema.

## 7. Retire o pendrive e inicie o HAOS

1. Pelo menu do Ubuntu, escolha **Desligar**. Remova o pendrive quando o sistema pedir ou depois que o mini-PC estiver desligado.
2. Deixe Ethernet e fonte conectadas. Ligue o mini-PC novamente; ele deve iniciar pelo SSD interno.
3. Se voltar ao Ubuntu ou à tela de instalação, confira se o pendrive foi retirado. Se não encontrar sistema, confira UEFI, Secure Boot e a ordem de boot do SSD.
4. A tela do HAOS no monitor pode mostrar texto e um endereço IP. Isso é normal: a configuração de uso acontece no navegador do outro computador. Depois, monitor e teclado podem ser retirados.

<details><summary>Alternativa: gravar o SSD fora do mini-PC</summary><p>Se o método com pendrive não funcionar e o SSD for removível, a documentação oficial também permite ligá-lo a outro computador por uma case USB compatível (NVMe ou SATA, conforme o disco). Com o equipamento desligado, remova o SSD seguindo o manual. Baixe a imagem Generic x86-64, use <strong>Flash from file → Select target → Flash!</strong> no Etcher e confira o SSD correto. Espere validar, ejete e recoloque o SSD no mini-PC. Isso também apaga o disco. Nunca tente gravar sobre o disco de onde seu Mac/Windows está rodando. <a href="https://www.home-assistant.io/installation/generic-x86-64/#method-2-installing-haos-directly-from-a-boot-medium">Ver o método oficial</a>.</p></details>

## 8. Agora, o primeiro acesso

A partir daqui, o caminho é o mesmo em qualquer central.

1. **Abra o painel:** no outro computador, na mesma rede, acesse `http://homeassistant.local:8123` e crie a sua conta. Se não abrir, veja [o que conferir](/instalar-haos/#se-o-endereco-nao-abrir).
2. **Conecte o Zigbee:** siga o guia do [ZBT-2 com ZHA](/zbt-dongles/) e adicione o primeiro aparelho.
3. **Faça o primeiro backup:** em **Configurações → Sistema → Backups**, com uma cópia fora da central. Guarde a chave de criptografia, porque a restauração pede por ela.

Depois disso, [crie a sua primeira automação](/primeira-automacao/). Para desligar a central, use **Configurações → Sistema → menu de energia → Desligar sistema** antes de retirar a fonte.

Referências da instalação: [HAOS Generic x86-64](https://www.home-assistant.io/installation/generic-x86-64/), [Ubuntu Desktop](https://ubuntu.com/download/desktop) e [balenaEtcher](https://etcher.balena.io/).
