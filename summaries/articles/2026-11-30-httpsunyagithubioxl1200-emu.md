# Emulator for Symbolics XL-1200 Lisp machine

Source: https://unya.github.io/xl1200-emu/

## Summary
XL1200-EMU is a register-level hardware emulator for the Symbolics XL1200 Lisp Machine workstation, written in C11. It emulates the 40-bit tagged Ivory Rev 4/4A processor and Merlin-II board, capable of booting unmodified Symbolics Genera 8.3 using either an included open-source Boot PROM or dumps of the original physical ROMs. The project was apparently started as a weekend AI-assisted experiment and grew into a substantial, well-documented emulator with 55 pages of documentation and 17 chip datasheets.

## Key takeaways
- Emulates the full Symbolics XL1200 at register level, including the 40-bit Ivory processor, Merlin-II C-Bus/B-Bus, SCSI-2, timers, NVRAM, and other peripherals
- Boots unmodified Genera 8.3 — users need their own distribution CD-ROM or disk image; original ROM dumps are optional but supported
- Written in portable C11 with optional AVX-512/ASM acceleration tiers, and ships as a stateless shared library (`libivory_core.so/.dll`)
- Includes a GUI workbench built on SDL3 and microui with floating windows, video capture, live debug IPC, and s7 Scheme scripting
- Supports Linux x86_64 and Windows x86_64 builds, with Nix Flake for reproducible builds and Wine CI
- The roadmap covers Chaosnet networking, memory expansion beyond 8 MW, color graphics, VMEbus support, and broader CPU/OS portability
- Largely or entirely AI-generated code, described self-deprecatingly as a "runaway experiment"