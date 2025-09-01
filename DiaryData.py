import requests
from bs4 import BeautifulSoup as bs
from datetime import datetime

def time():
    print(datetime.now())

def weather():
    url = "https://www.avamet.org/mxo_i.php?id=c16m021e03"

    result = requests.get(url)
    soup = bs(result.content, "html.parser")

    TempData = ("temp_mit", "hora", "temp_min", "temp_max", "hrel", "prec")

    for i in TempData:
        print (soup.find("div", attrs={"id": i }).text)

    wind = soup.find_all("div", attrs={"id": "vent"})
    wind_current = wind[0].text
    wind_max = wind[1].text

    print(wind_current, wind_max, sep="\n")

if __name__ == "__main__":
    time()
    weather()