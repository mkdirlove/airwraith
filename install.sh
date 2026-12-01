#!/bin/bash

set -e

clear
echo "Installing AirWraith..."

INSTALL_DIR="/data/data/com.termux/files/usr/share/doc/AIRWRAITH"
BIN_DIR="/data/data/com.termux/files/usr/bin"

if [ -d "$INSTALL_DIR" ]; then
  echo "[*] Existing AirWraith directory found. Replace it? [y/N]"
  read -r ans
  if [ "$ans" = "y" ] || [ "$ans" = "Y" ]; then
    rm -rf "$INSTALL_DIR"
  else
    echo "Installation cancelled."
    exit 0
  fi
fi

git clone https://github.com/mkdirlove/WI-TOOLKIT.git "$INSTALL_DIR"

cat > "$BIN_DIR/airwraith" << 'WRAP'
#!/bin/bash
python3 /data/data/com.termux/files/usr/share/doc/AIRWRAITH/airwraith.py "$@"
WRAP

chmod +x "$BIN_DIR/airwraith"

echo "AirWraith installed successfully."
echo "Run: sudo airwraith"
