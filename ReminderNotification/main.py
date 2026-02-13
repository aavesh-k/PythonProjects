import time
from plyer import notification

while True:
    notification.notify(title= "Be Hydrated!", message= "You need to drink some water.")

    time.sleep(5)

# You can always change the time for notification.