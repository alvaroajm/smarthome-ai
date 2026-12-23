---
title: "MQTT in Home Assistant: brokers, topics and retained messages"
slug: mqtt
key: mqtt
description: "Follow a sensor reading through an MQTT broker and find where a missing or stale value entered the system."
category: Further learning
icon: book
order: 109
featured: true
level: avancado
section: artigo
reading: 2 min read
date: 2026-12-23
tags: [MQTT, Mosquitto, Zigbee2MQTT]
---

A temperature sensor reads 21.5 degrees. How does that number reach a dashboard? With MQTT, one client publishes a message to a named topic, a broker distributes it and other clients subscribe to that topic.

## Follow one reading

Suppose a test client publishes the value `21.5` to `home/office/temperature`. The topic identifies the reading. The payload carries the value. The broker does not decide whether that number is Celsius or Fahrenheit. The receiving application needs that context.

A client subscribed to `home/office/temperature` receives that reading. A subscription to `home/office/+` also includes other topics one level below the office, such as humidity.

## Decide whether you need a broker

[Zigbee2MQTT](/en/zigbee2mqtt/) uses a broker to communicate with Home Assistant. A Zigbee network managed directly through ZHA does not require one. If you already use the ESPHome native API, you can keep that connection without adding MQTT.

## Diagnose a stale dashboard

1. In the MQTT integration, listen to the specific sensor topic. Avoid publishing to a real device command topic during a test.
2. Cause a measurable change and look for a fresh message. If none arrives, check the publisher, broker address and exact topic spelling.
3. If a message arrives, compare its format with what the entity expects. A plain number differs from a JSON object containing a temperature field.
4. If the value appears immediately after subscribing, check whether the broker delivered a retained message. It can represent the last known value even when the sensor is offline.

MQTT discovery describes entities to Home Assistant. The state topic supplies their readings. Checking both helps explain why a device can be listed but show no current value.

Source: [Home Assistant MQTT integration](https://www.home-assistant.io/integrations/mqtt/).
