# How to Make Real Pixel Art Games with AI

Source: https://mopan.ai/blog/how-to-make-real-pixel-art-games-with-ai

## Summary
AI-generated pixel art games often look sloppy because AI tools ignore the fundamental craft rules of pixel art — a deliberate grid-based medium where every pixel is intentionally placed. This guide outlines eight principles that, when communicated clearly to an AI coding agent, produce results that look genuinely hand-crafted rather than AI-generated. The article draws on advice from professionals like Celeste's artist Pedro Medeiros and references open-source tools and Agent Skills that encode these rules for automated workflows.

## Key takeaways
- **One grid:** Set a fixed canvas size (e.g. 640×360) before anything is drawn; every asset, character, tile, and text must live on that same grid — mixing pixel sizes ("mixels") is the most visible amateur mistake.
- **Whole-number scaling only:** Enlarge the canvas by 2×, 3×, etc. using nearest-neighbor sampling; fractional scaling (2.37×) creates uneven pixel blocks and blurry edges.
- **One palette:** Use 16–64 colors for the entire game; build color ramps that shift hue (shadows lean purple, highlights lean yellow) rather than just changing brightness.
- **One light direction:** Shade with flat color patches from a single direction (typically top-left); avoid "pillow shading" (darkening toward edges) and uniform black outlines.
- **Depth from layers:** Build scenes with parallax layers (sky, background, play layer, foreground) where far layers are lower contrast and move slower than near ones.
- **Motion in whole pixels:** Animate frame-by-frame; never rotate or scale sprites in code, and use palette-step fading instead of transparency for particles.
- **Fix generated art before use:** AI image models don't produce real pixel grids — snap generated images to the grid, pick one color per cell (never average), reduce to your palette, and make edges fully opaque or fully transparent.
- **Give the AI numbers, not vibes:** Vague prompts like "pixel art style" produce average results; explicit numbers (canvas size, palette count, tile size, frame count) give the agent rules it can follow and you can verify.