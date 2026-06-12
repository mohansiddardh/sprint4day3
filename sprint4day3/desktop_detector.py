import psutil
import pygetwindow as gw

class StateDetector:

    def running_apps(self):

        apps = []

        for p in psutil.process_iter():
            apps.append(p.name())

        return apps

    def active_window(self):
        return gw.getActiveWindow().title