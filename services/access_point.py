from time import sleep
import network

from globals import AP_AUTHMODE, AP_PASSWORD, AP_SSID


# Starts and manages the ESP32 Wi-Fi access point.
class AccessPointService:
    def __init__(self, ssid=AP_SSID, password=AP_PASSWORD, authmode=AP_AUTHMODE):
        self.ssid = ssid
        self.password = password
        self.authmode = authmode
        self.ap = network.WLAN(network.AP_IF)

    # Enable the access point and print connection details.
    def start(self):
        self.ap.active(True)
        self.ap.config(
            essid=self.ssid,
            authmode=self.authmode,
            password=self.password,
        )

        while not self.ap.active():
            sleep(0.1)

        print("Wi-Fi access point started")
        print("SSID:", self.ssid)
        print("Password:", self.password)
        print("Open http://{}/".format(self.ap.ifconfig()[0]))

        return self.ap
