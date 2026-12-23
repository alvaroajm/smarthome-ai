---
title: "Matter and Thread: what your smart home needs"
slug: matter-thread
key: matter-thread
description: "Read the label on a smart device, identify the network it uses and check whether you need a Thread border router."
category: Step by step
icon: book
order: 5
featured: true
level: basico
section: artigo
reading: 2 min read
date: 2026-12-23
tags: [Matter, Thread, Wi-Fi]
---

Two boxes can carry the same Matter logo and require different equipment at home. Look for the network printed next to the logo before you buy.

## Read the box

**Matter** defines how a controller and a device describe and exchange commands. **Thread** is one network that can carry those commands. Wi-Fi and Ethernet can carry Matter traffic too.

| Product label | What to check at home |
| --- | --- |
| Matter over Wi-Fi | A Matter controller and Wi-Fi coverage where the device will live |
| Matter over Thread | A Matter controller and a Thread border router connected to the home network |
| Zigbee | A compatible Zigbee coordinator or bridge |
| Thread without a Matter logo | Check the supported ecosystem and protocol in the manual |

## Work through a purchase

Imagine a battery-powered contact sensor marked **Matter over Thread**. First check whether a hub or speaker you already own provides the border router function. Look up the exact model and generation. A border router connects the Thread network to your home network. The controller manages the device. One product may fill both roles.

Next, check that your controller supports the feature you want. A contact sensor might report open and closed while a vendor-specific setting is only available in its own app.

## Pair one device first

Set up the Matter integration and check the Thread network in Home Assistant. Use the companion app to add the device with its setup code. Keep the code private for future pairing. Test a state change in the final location before buying more sensors.

If your [Zigbee network](/en/zigbee/) already works, you can keep it while evaluating Matter separately.

Sources: [Matter in Home Assistant](https://www.home-assistant.io/integrations/matter/) and [Thread networks](https://www.home-assistant.io/integrations/thread/).
