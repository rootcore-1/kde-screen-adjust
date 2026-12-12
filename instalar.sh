#!/bin/bash
set -e
ORIGEM="$(cd "$(dirname "$0")" && pwd)"
DESTINO="$HOME/.local/share/ajuste-de-tela"

mkdir -p "$DESTINO" "$HOME/.local/share/applications"
cp -r "$ORIGEM/kwin6_effect_ajustetela" "$ORIGEM/modelo" "$ORIGEM/ajuste_de_tela.py" "$DESTINO/"

cat > "$HOME/.local/share/applications/ajuste-de-tela.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=Ajuste de Tela
Comment=Saturação e brilho da tela no KDE Plasma
Exec=python3 $DESTINO/ajuste_de_tela.py
Icon=preferences-desktop-display-color
Terminal=false
Categories=Utility;Settings;
EOF

echo "Instalado. Procure por 'Ajuste de Tela' no menu de aplicativos."