# Panel Cutout Dimensions for USB, RJ45, M12, DB9 and XLR Connectors

Source: https://mm7382.github.io/pec-ai-agent-training/connector-panel-cutouts.html

## Summary
This article is a reference guide for engineers and makers who need to cut precise holes in enclosure panels for common connectors. It provides a table of exact cutout dimensions for rectangular connectors (USB-A, DB9, RJ45 keystone) and round/D-shaped connectors (XLR, RJ45 panel mount, HDMI, USB-C, USB-A D-type, M12, 3.5mm audio), sourced from manufacturer drawings. It also covers clearance considerations for plug bodies and demonstrates a simple gap calculation to verify fit before production.

## Key takeaways
- **USB-A** (standard shell) requires a **16.55 × 14.55 mm** rectangular cutout with ~1.38 mm corner radius; mounting holes are 24 mm apart horizontally.
- **DB9** requires a **19.74 × 11.18 mm** rectangular cutout with a 24.99 mm mounting pitch.
- **RJ45 keystone** snap-in needs a **14.7 × 19.2 mm** rectangular cutout; always verify panel thickness and latch position.
- **XLR** and **Neutrik etherCON RJ45** both use a **Ø24.0 mm** round hole with mounting holes 19 mm apart horizontally and 24 mm vertically.
- **USB-C** panel parts use a **Ø20.8 ±0.1 mm** round hole with an anti-rotation flat (19.4 mm flat-to-arc measurement).
- **M12 A-coded (Pg9)** requires a **Ø15.3 mm** hole (+0.1 mm tolerance); an optional flat uses a 13.5 mm dimension.
- **3.5 mm audio jacks** are specified by thread (M9 × 0.8) rather than a recommended hole diameter — check the specific part drawing.
- Always verify plug/overmould clearance separately from the panel cutout, measuring the widest point of a sample before committing to production dimensions.
- When calculating fit, account for positional shift: a 0.5 mm nominal gap becomes only 0.1 mm with a 0.4 mm shift off-center.