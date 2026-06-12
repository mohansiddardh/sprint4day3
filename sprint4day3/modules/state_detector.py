import pygetwindow as gw

class StateDetector:

    def active_window(self):

        try:
            return gw.getActiveWindow().title
        except:
            return "Unknown"