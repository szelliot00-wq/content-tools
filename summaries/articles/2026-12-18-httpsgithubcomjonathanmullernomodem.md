# NoModem – LTE on a $5 ESP32-S3: no modem chip, no SIM card

Source: https://github.com/jonathanmuller/NoModem

## Summary
NoModem is an open-source project that turns a ~$5 ESP32-S3 microcontroller into a functional 4G LTE device — no dedicated modem chip, no physical SIM card required. It repurposes the chip's Wi-Fi radio as a software-defined radio (SDR) and implements the full LTE protocol stack in software, using a SoftSIM (a SIM profile as a file) for authentication. The project is proven in lab conditions (24/24 successful connections), delivering a real IP address and working UDP/TCP sockets through an operator's network.

## Key takeaways
- The ESP32-S3's Wi-Fi radio is bypassed and used as a raw SDR, processing 16–40 million I/Q samples per second to handle LTE signals.
- The entire LTE stack runs on two 240 MHz cores with 512 KB RAM: PHY, MAC, RLC, PDCP, RRC, NAS, SIM authentication (Milenage), encryption, and lwIP sockets.
- A SoftSIM (profile file from providers like Monogoto or Onomondo) replaces a physical SIM card entirely.
- A receive-only cell scanner is included and legal to use in most countries — no SoftSIM needed, just an ESP32-S3 and a USB cable.
- Transmitting on LTE frequencies is strictly lab-only due to licensing laws; the project requires a shielded setup and authorized test cell.
- Current limitations include ~1 minute link duration before reconnection, 0.4–2 s uplink latency per small packet, and experimental 20 MHz support.
- Licensed under AGPL-3.0; built on parts from srsRAN 4G and ESPARGOS esp-sdr.