import schedule
import time
import threading

class Scheduler:

    def add_job(self, seconds, func):

        schedule.every(seconds).seconds.do(func)

    def run(self):

        def worker():

            while True:

                schedule.run_pending()
                time.sleep(1)

        threading.Thread(
            target=worker,
            daemon=True
        ).start()