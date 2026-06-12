import psutil

class DesktopDetector:

    def running_apps(self):

        apps = []

        for p in psutil.process_iter(["name"]):
            apps.append(p.info["name"])

        return apps