# Use for global variables

import network


# LED startup indicator settings
LED_PIN = 2
BLINK_COUNT = 3
BLINK_DELAY = 0.2

# Wi-Fi access point settings
AP_SSID = "ESP32-Hello"
AP_PASSWORD = "12345678"

try:
    AP_AUTHMODE = network.AUTH_WPA_WPA2_PSK
except AttributeError:
    AP_AUTHMODE = 3

# HTTP server settings
HTTP_PORT = 80
HTML_FILE = "resources/index.html"

# Fallback HTML page if the file cannot be loaded
FALLBACK_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ESP32 Hello</title>
</head>
<body>
    <h1>esp32 hello</h1>
</body>
</html>
"""
