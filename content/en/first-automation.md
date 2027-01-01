---
title: "Your first Home Assistant automation: lights at sunset"
slug: first-automation
key: primeira-automacao
description: "Turn on a lamp at sunset in the visual editor. Test the action separately, then use traces to check the actual trigger."
category: Step by step
icon: book
order: 7
featured: true
level: basico
section: artigo
reading: 2 min read
date: 2026-12-23
updated: 2026-12-31
tags: [Home Assistant, Automation, Lighting]
---

Start with one lamp you can already switch from the [Home Assistant dashboard](/en/home-assistant/). Choose a lamp you can see during the test. Check the location and time zone of your home, since the sunset time depends on them.

## Build a rule you can test

1. Open **Settings → Automations & scenes** and create an empty automation.
2. Under **When**, add a **Sun** trigger. Choose **Sunset** with zero offset.
3. Leave the conditions empty for the first test.
4. Under **Then do**, choose **Light: Turn on**. Target the lamp itself. Selecting an area can affect other lights.
5. Save the rule as **Living room lamp at sunset**.

## Test the action and the trigger separately

Switch the lamp off. Choose **Run actions** in the automation menu. The lamp should light up immediately. This checks the target and action. The sunset trigger still needs its own test.

Before the next sunset, leave the automation enabled and switch the lamp off again. After sunset, open **Traces** and inspect the run closest to the expected time. A lamp that was already on may show no visible change even when the rule worked.

## If the lamp stays dark

| What you observe | What to check |
| --- | --- |
| No trace at sunset | Was the automation enabled before sunset? Check the home location and time zone. |
| A trace reaches the action | Check the selected entity and try it on the dashboard. |
| The lamp turns off again | Check its history for a competing automation or schedule. |

If the room gets dark early, try an offset of minus 15 minutes and observe it for a few evenings. Change one setting at a time.

## The first automation in my home

My first one used a **presence sensor**: the light comes on when someone walks in and goes off afterwards. I started with the **bathroom**, the **kitchen** and the **hallway**.

This guide starts with sunset because you don't need to buy a sensor for it. Once your rule works, presence is a good second step.

Sources: [Automation basics](https://www.home-assistant.io/getting-started/automation/) and [testing and traces](https://www.home-assistant.io/docs/automation/troubleshooting/).
