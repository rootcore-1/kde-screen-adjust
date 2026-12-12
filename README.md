Este projeto foi desenvolvido apartir kwin-grayscale-effect, sendo o meu primeiro projeto
CREDITOS PARA Murat Çileli e Martin Gräßlin.

This project has made by kwin-grayscale-effect, being my first project
CREDITS FOR Murat Çileli e Martin Gräßlin.

# KDE Screen Adjust

A small desktop app for KDE Plasma 6 (Wayland) that adjusts the saturation
and brightness of the whole screen, with values up to 500%.

## How it works
The app generates a KWin scripted effect from a template, installs it with
`kpackagetool6` and loads it through D-Bus (`qdbus6`). Saturation and
brightness use KWin's built-in effect properties.

## Requirements
- KDE Plasma 6 on Wayland (tested on Plasma 6.8.4, Arch Linux)
- Python 3 and PySide6 (`sudo pacman -S pyside6`)

## Install
    ./instalar.sh

Then open "Ajuste de Tela" from the application menu.

## Known limitations
- KDE Plasma only (no GNOME/Sway backend yet)
- The effect does not appear in System Settings > Desktop Effects
- The effect must be re-applied after a reboot
- No gamma or per-channel RGB control yet

## Roadmap
- Gamma and RGB channels (custom KWin C++ effect or ICC profile)
- Remember last values
- Backends for other desktop environments

## Credits
Based on [kwin-grayscale-effect](https://github.com/lliurex/kwin-grayscale-effect)
by Murat Çileli and Martin Gräßlin (GPL).

## License
GPL-3.0