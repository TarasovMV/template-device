# main.py -- run on device startup

from modules.led import LedController
from services.access_point import AccessPointService
from services.web_server import WebServerService


# Create and run the main device services.
led_controller = LedController()
access_point_service = AccessPointService()
web_server_service = WebServerService()

led_controller.blink_startup()
access_point_service.start()
web_server_service.start()
