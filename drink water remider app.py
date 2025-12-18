import time
from win10toast import ToastNotifier
toaster=ToastNotifier()


current_time_struct = time.localtime()


def water_reminder(interval_hours=1):
    while True:
        toaster.show_toast(       
    
        "Health care notification",
        "please drink one glass of water",
        duration=10,  
        
       
        threaded=False 
    )       
        time.sleep(interval_hours*60*60)

water_reminder(1)

