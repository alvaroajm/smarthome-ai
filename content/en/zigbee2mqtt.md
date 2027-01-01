---
title: "ZHA or Zigbee2MQTT: how to choose for an existing network"
slug: zigbee2mqtt
key: zigbee2mqtt
description: "Compare device support, maintenance and migration effort before changing how Home Assistant manages Zigbee."
category: Further learning
icon: book
order: 91
featured: true
level: avancado
section: artigo
reading: 3 min read
date: 2026-12-23
updated: 2026-12-31
tags: [Zigbee, MQTT, Zigbee2MQTT, ZHA]
---

Start with a specific problem. For example, a wall switch may turn a light on and off while a double press never appears in your automation editor. Check support for that event before changing your whole network.

## How it works in my home

I use Zigbee2MQTT in [my own home](/en/about/), with **98 devices**. The coordinator is the ZBT-2, connected by USB to a mini PC that runs nothing but Home Assistant OS.

- **Why I chose Zigbee2MQTT:** it supports more devices and gives me more settings to adjust. In return, it is more complicated and takes more work. If I were starting today, I would go with ZHA.
- **What went wrong:** before the ZBT-2, I used an SLZB-MR3 connected over the network, through Ethernet with PoE. It became very slow, which I put down to my mesh network. I moved the same adapter to USB on the mini PC and changed the configuration, but Zigbee2MQTT would no longer start.
- **What fixed it:** I replaced the SLZB-MR3 with the ZBT-2, on a USB 2 connection. Zigbee2MQTT worked again and, with the adapter plugged straight into USB, the network became much faster.
- **What I keep off this network:** the Philips Hue lights stay on the Philips Hue Bridge, and the ZBT-1 handles the Thread network.

### My network map

<figure class="ha-screen" style="max-width:560px;margin-inline:auto"><a href="/static/img/rede-zigbee-20261231/mapa-sanitizado.webp" target="_blank" rel="noopener" aria-label="Enlarge the Zigbee network map"><img src="/static/img/rede-zigbee-20261231/mapa-sanitizado.webp" alt="Zigbee network map, with the coordinator at the top and lines linking the plugs, switches, sensors and routers in each room. Labels are in Portuguese." width="1614" height="3591" loading="lazy" decoding="async"></a><figcaption>My Zigbee network in a scan from 31 December 2026. In this copy, I replaced people’s names, device addresses and a few sensor names. The labels are in Portuguese.</figcaption></figure>

The scan found the path of 74 devices: **21 talk straight to the coordinator**, and the other 53 go through one or more routers, such as mains-powered plugs and switches.

- **Number beside the name:** the signal of the link to the next device on the path (LQI). It runs from 0 to 255, and higher is better.
- **Solid or dashed line:** the devices themselves reported the solid ones; the dashed ones are estimates.
- **Red line:** a signal below 90, a cut-off chosen for this map.

Zigbee routes change on their own, so the map is a snapshot of that day.

## Compare the paths

**ZHA** connects Home Assistant directly to a compatible coordinator. **Zigbee2MQTT** manages the coordinator in a separate service and exchanges messages with Home Assistant through an [MQTT broker](/en/mqtt/).

For a first [Zigbee installation](/en/zigbee/), ZHA keeps the number of services small. Zigbee2MQTT is worth evaluating when an exact device feature is documented there or when you want the Zigbee service to run separately.

## Check the model and the feature

1. Record the manufacturer and model identifier reported by the device. Similar-looking switches can have different electronics.
2. Search the [Zigbee2MQTT device catalogue](https://www.zigbee2mqtt.io/supported-devices/) for that identifier.
3. Read the exposed actions. Look specifically for the event you need, such as a double press.
4. Check whether the [coordinator](/en/zbt-dongles/) is supported by the software you plan to use.

## Plan a reversible trial

Back up the current configuration and list the device names, entity IDs and automations you depend on. A single coordinator cannot serve both managers at the same time. If you have a spare coordinator, try one nonessential device on a separate test network.

Allow time for re-pairing and checking automations. Verify the original problem with the test device. If double presses still fail, investigate the device model or event mapping before moving everything else.

Sources: [ZHA](https://www.home-assistant.io/integrations/zha/) and [Zigbee2MQTT getting started](https://www.zigbee2mqtt.io/guide/getting-started/).
