---
title: "Choosing a Home Assistant hub: Green, Raspberry Pi or mini PC"
slug: hardware
key: hardware
description: "Compare three ways to run Home Assistant OS and budget for storage, radios, power and maintenance."
category: Further learning
icon: book
order: 104
featured: true
level: avancado
section: artigo
reading: 2 min read
date: 2026-12-23
tags: [Hardware, Raspberry Pi, Home Assistant]
---

Start with the jobs your hub will run every day. A few light schedules and a dashboard require a different setup from several camera streams. Write down which services need to keep working when you restart another computer.

## Compare complete systems

| Option | A good fit when | Include in the budget |
| --- | --- | --- |
| Home Assistant Green | You want a dedicated hub with Home Assistant OS already installed | Network connection and any additional radio adapters |
| Raspberry Pi 5 | You have parts to reuse or enjoy assembling a small computer | Suitable power supply, case, cooling and storage |
| x86-64 mini PC | You want more room for other services or already own compatible hardware | SSD, memory, idle power use and backup storage |

A low board price can be misleading. Compare what it costs to put a working system on the shelf. For a used mini PC, check whether its storage is healthy and whether you can install the operating system you intend to use.

## Pick a location before buying radios

Choose a spot with Ethernet, ventilation and access to power. If the computer lives in a metal cabinet, plan where the [Zigbee coordinator](/en/zbt-dongles/) will go. A USB extension cable can move the radio away from the enclosure and nearby USB equipment.

## Plan for a failed drive

Keep a backup somewhere other than the hub. Record where the backup and its recovery information live. Before moving an existing installation, check that you can retrieve both. Keep the old system available but powered down until you have tested the replacement.

For a first installation, follow the [Home Assistant OS guide](/en/install-haos/) and confirm that the dashboard works before adding radios.

Source: [Home Assistant installation options](https://www.home-assistant.io/installation/).
