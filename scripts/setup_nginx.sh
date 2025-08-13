#!/bin/bash
set -u

mkdir -p logs
LOG_FILE="logs/provisioning.log"

echo "[INFO] Starting Nginx installation..." >> $LOG_FILE

# If not Linux (e.g., msys/mingw on Windows), just log and exit 0 to avoid Python error
case "$OSTYPE" in
  linux-gnu*) : ;;  # continue
  *) 
    echo "[INFO] Non-Linux host detected (OSTYPE=$OSTYPE). Skipping Nginx install." >> "$LOG_FILE"
    exit 0
    ;;
esac

#Check if nginx is already installed
if command -v nginx >/dev/null 2>&1; then
    echo "[INFO] Nginx is already installed." >> $LOG_FILE
    exit 0
fi

#Try installing nginx
if command -v apt-get >/dev/null 2>&1; then
  sudo apt-get update && sudo apt-get install -y nginx
elif command -v yum >/dev/null 2>&1; then
  sudo yum install -y nginx
else
  echo "[ERROR] No supported package manager found." >> "$LOG_FILE"
  exit 1
fi

# Verify installation
if command -v nginx >/dev/null 2>&1; then
  echo "[INFO] Nginx installed successfully." >> "$LOG_FILE"
else
  echo "[ERROR] Nginx installation failed." >> "$LOG_FILE"
  exit 1
fi