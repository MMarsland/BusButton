import requests
from gpiozero import Button, LED, Buzzer
from env import appID, apiKey


def getNextBusTime(appID, apiKey, stopNumber, routeNumber):

    response = requests.get(f"https://api.octranspo1.com/v2.0/GetNextTripsForStop?appID={appID}&apiKey={apiKey}&stopNo={stopNumber}&routeNo={routeNumber}")

    try:
        if response.status_code == 200:

            print(response.json()) # Example Purposes

            trips = response.json()["GetNextTripsForStopResult"]["Route"]["RouteDirection"]["Trips"]["Trip"]

            minuites = trips[0]["AdjustedScheduleTime"]

            return minuites
            
    except Exception as e:
        # There was an error getting the time
        pass
    return -1



if __name__ == "__main__":
    # Bus Button Main Program
    print("Starting the Bus Button")

    # appID = ""
    # apiKey = ""

    button = Button()
    buzzer = Buzzer()
    led = LED()

    stopNumber = 2358
    routeNumber = 2

    while (True):
        # Pause execution until the button is pressed
        button.wait_for_press()
        
        minuites = getNextBusTime(appID, apiKey, stopNumber, routeNumber)

        if (minuites != -1):
            print(f"A bus is coming in {minuites} minuites!")
            led.blink(n=minuites, background=True)
            buzzer.beep(n=minuites)
            
        else:
            # Alert the user that there was an error
            buzzer.beep(on_time=5, n=1)