---
level: avancado
title: Sensors with ESPHome and ESP32
slug: esphome-esp32
key: esphome-esp32
description: Build temperature, presence and energy sensors with ESP32 and ESPHome, without coding in C: components, your first project and Home Assistant integration.
category: DIY & firmware
icon: chip
order: 105
featured: true
section: artigo
reading: 5 min read
date: 2026-09-22
updated: 2026-12-31
tags: [ESPHome, ESP32, DIY, YAML, Sensors]
---

A sensor that fits exactly where you need it. A button that triggers your favourite scene. A tiny screen showing the bedroom temperature. **ESP32 + ESPHome** lets you build these small projects and connect them to Home Assistant.

**IoT** means connected objects exchanging information. **DIY** is doing it yourself. Here, your board talks to the hub over the local network; you don't need a manufacturer's app for each project.

## What I use at home

In [my own home](/en/about/), ESPHome runs on ESP32 devices that do three jobs:

- **Touch screens:** they show information and give me shortcuts to each room, as in the photo just below.
- **Bluetooth Proxy:** it brings Bluetooth devices that are far from the hub into Home Assistant.
- **Infrared (IR) receivers:** they read the signals from remote controls.

The [example gallery](/en/esphome-examples/) covers all three types.

## Two ways to start

<figure class="ha-screen"><a href="/static/img/casa-do-autor/tela-esphome.jpg" target="_blank" rel="noopener" aria-label="Enlarge: ESP32-S3 display I set up with ESPHome, showing weather, a chart and room shortcuts."><img src="/static/img/casa-do-autor/tela-esphome.jpg" alt="ESP32-S3 display I set up with ESPHome, showing weather, a chart and room shortcuts." width="960" height="1280" loading="lazy" decoding="async"></a><figcaption>ESP32-S3 display I set up with ESPHome, showing weather, a chart and room shortcuts. Photo of my own setup.</figcaption></figure>

ESP32 development boards offer connections for sensors, buttons and screens. There are many variants: check the chip, the pinout, the memory and the components before following a recipe.

The **ATOM-S3** includes a small screen and a button, useful for controls and information. Configuring the screen and its components is specific to the board. It should not be confused with the **ATOM Echo**, which has audio hardware and an official tutorial for using Assist.

## ESPHome Device Builder: the dashboard for your projects

**ESPHome** is an open-source project from the Open Home Foundation, backed by Nabu Casa. The **Device Builder** can be installed as an App on HAOS and organises your devices from the browser.

<figure class="ha-screen"><a href="/static/img/minha-instalacao-20261021/esphome-projetos-sanitizado.png" target="_blank" rel="noopener" aria-label="Enlarge: My projects in ESPHome Device Builder, showing the state of each device."><img src="/static/img/minha-instalacao-20261021/esphome-projetos-sanitizado.png" alt="My projects in ESPHome Device Builder, showing the state of each device." width="1697" height="927" loading="lazy" decoding="async"></a><figcaption>My projects in ESPHome Device Builder, showing the state of each device. Interface in Portuguese; one card is hidden.</figcaption></figure>

1. In **Settings → Apps**, open the store and install **ESPHome Device Builder**.
2. Start the App and open the web interface.
3. Choose **Create device** and follow the new-configuration wizard.
4. Confirm the board type and the Wi-Fi network.
5. Use **Install** and follow the USB flashing option. In the browser, use Chrome or Edge on a computer, with a secure context and Web Serial support.
6. Add the discovered device in **Settings → Devices & services → ESPHome**.

After the first install, and with the network working, many updates can be sent over Wi-Fi. The exact path depends on the board and the configuration.

## Do I need to know how to code?

You don't need to start by writing C++. ESPHome uses **YAML**, a file that describes the components and what they should do. The wizard builds the base; ready-made projects save a lot of work. Custom sensors and screens may still require editing that file.

An **AI can be a good tutor**: explaining each part, adapting an example and helping you interpret errors. A useful request is:

> "I have this ESP32 board and this sensor. Use the current ESPHome documentation, explain the connections and propose a minimal configuration. Don't invent pins; tell me what I need to confirm."

State the exact model and don't include real passwords in the request. Compare the answer with the documentation, use **Validate** and test one component at a time. A configuration that compiles still has to match the physical wiring.

## Voice with ESP32

With a compatible microphone, speaker and configuration, an ESP32 device can act as a voice point for **Assist**. The [official ATOM Echo tutorial](https://www.home-assistant.io/voice_control/thirteen-usd-voice-remote/) offers browser-based installation.

The board captures and plays back audio; recognition and the response can use local processing on the system or cloud services, depending on the configuration. You don't have to start with voice: a scene button is usually a simpler project.

## Your first project

Start with a **temperature sensor or a button powered over USB**, at low voltage. Once it shows up in Home Assistant, create the automation from the visual editor. Projects wired to mains power require suitable components and installation by a qualified professional.

## Ready-made examples to copy

I've put together a gallery of **complete ESPHome configurations** — a Bluetooth Proxy, an IR receiver, Thread devices and displays — ready to copy and adapt to your Home Assistant: the **[ESPHome examples gallery](/en/esphome-examples/)**.

[Back to Home Assistant](/en/home-assistant/).

Sources: [getting started with ESPHome](https://esphome.io/install/getting-started/), [install ESPHome](https://esphome.io/install/), [ESP32-DevKitC](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html), [ATOM-S3](https://docs.m5stack.com/en/core/AtomS3) and [Nabu Casa and the Open Home Foundation](https://www.nabucasa.com/).
