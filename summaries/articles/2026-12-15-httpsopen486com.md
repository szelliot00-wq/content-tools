# Open 486

Source: https://open486.com/

## Summary
Open486 is an ongoing project to recreate a 486-class PC using an FPGA (Digilent Arty A7-100T), including a custom CPU core and x87 FPU running at 85 MHz. The system boots DOS and Windows 95 OSR2.5, supports Sound Blaster audio, FM music, and Ethernet networking. The project is still in active development, with source code planned for release under the Apache 2.0 license.

## Key takeaways
- The FPGA implementation runs at 85 MHz and includes a custom 486-compatible CPU core with integrated x87 FPU.
- It successfully boots DOS and Windows 95 OSR2.5, including networking (DHCP and web browsing) and game audio (Sound Blaster + FM).
- Benchmark scores include TOPBENCH 325 and partial CrystalMark Retro results; 2D acceleration is partly implemented but text rendering is not yet accelerated.
- Recent updates include CD-ROM support via SD card, an experimental 90 MHz Core 3, and faster video memory.
- Upcoming work targets faster text rendering, higher overall speed, improved sound, and the initial source code release.
- The full source will be published under Apache 2.0 once ready, making it reproducible for retro PC and FPGA enthusiasts.