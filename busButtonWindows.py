import requests
from env import appID, apiKey
import time


def getNextBusTime(appID, apiKey, stopNumber, routeNumber):

    response = requests.get(f"https://api.octranspo1.com/v2.0/GetNextTripsForStop?appID={appID}&apiKey={apiKey}&stopNo={stopNumber}&routeNo={routeNumber}")

    try:
        if response.status_code == 200:

            print(f"\n{response.json()}") # Example Purposes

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

    stopNumber = 2358
    routeNumber = 2

        
    minuites = getNextBusTime(appID, apiKey, stopNumber, routeNumber)

    if (minuites != -1):
        print(f"\nA bus is coming in {minuites} minuites!")
            