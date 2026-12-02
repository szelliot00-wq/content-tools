# TinyGo 0.45.0 Released

Source: https://github.com/tinygo-org/tinygo/releases/tag/v0.45.0

## Summary
TinyGo 0.45.0 is the project's largest release to date, incorporating over 560 commits since 0.44.0. The release significantly expands the `reflect` package, improves Linux process management, boosts compiler performance, and adds initial support for the new ESP32-P4 chip. It also broadens hardware support with new boards, PSRAM support on several ESP32 variants, and many peripheral driver fixes across AVR, ESP32, and RP2 families.

## Key takeaways
- **Go 1.26 required**: This release drops support for older Go versions.
- **Major reflect expansion**: New runtime type construction (`StructOf`, `FuncOf`, `MapOf`), function/method calls via `Value.Call` and `MakeFunc`, and channel operations are now supported.
- **Linux process management**: `os` now uses `posix_spawn`, enabling `Process.Wait`, `Kill`, and `Signal`.
- **Compiler performance**: Faster builds via shared type/constant creation, and improved escape analysis keeps more values on the stack.
- **ESP32-P4 support**: Initial support for the new chip, including USB serial, PSRAM, GDMA, I2C, SPI, and the cores scheduler.
- **New PSRAM support**: ESP32 WROVER, ESP32-S3 Octal, and Pimoroni Pico Plus 2 now support PSRAM.
- **ESP32-C6 additions**: WiFi, PWM, SPI, flash access, and a true RNG driver are now available.
- **New machine/watchdog package** and capacitive touch support for ESP32 and ESP32-S3.
- **Extensive I2C fixes**: Broad fixes for AVR and the entire ESP32 family covering NACK detection, bus recovery, and timing.
- **New boards**: Waveshare ESP32-P4-NANO, Elecrow CrowPanel ESP32-P4, Adafruit ESP32-S3 Feather TFT, and Arduino Nano R4.
- **Runtime improvements**: `Pinner` support, min-heap timer queue, and smarter heap growth.