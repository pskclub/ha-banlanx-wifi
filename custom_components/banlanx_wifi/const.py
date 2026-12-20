"""Constants for the BanlanX Wi-Fi LED integration."""

from __future__ import annotations

from datetime import timedelta

DOMAIN = "banlanx_wifi"

CONF_NETWORK = "network"
CONF_DEVICE = "device"

DEFAULT_NETWORK = "192.168.1.0/24"
# Largest network the setup scan will probe (a /22). Bigger ones take too long.
MAX_SCAN_HOSTS = 1022

SCAN_INTERVAL = timedelta(seconds=15)
