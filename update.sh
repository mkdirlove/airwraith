#!/bin/bash

set -e

clear
echo "Updating AirWraith..."

INSTALL_DIR="/data/data/com.termux/files/usr/share/doc/AIRWRAITH"

rm -rf "$INSTALL_DIR"
git clone https://github.com/mkdirlove/WI-TOOLKIT.git "$INSTALL_DIR"

cd "$INSTALL_DIR"
bash ./install.sh
