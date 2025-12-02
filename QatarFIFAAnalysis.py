#SCRAPING DATA FROM ALL PREVIOUS WORLD CUPS
from bs4 import BeautifulSoup
import requests
import pandas as pd
years = []
for i in range(1930, 2022, 4):
    if i ==1942:
        continue
    if i == 1946:
        continue
    years.append(i)
def getMatches(year):
    url = f'https://en.wikipedia.org/wiki/{year}_FIFA_World_Cup'
    headers = {
        'User-Agent': 'WorldCup/1.0 (karabo1306@gmail.com) Python-requests'
    }

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'lxml')
    #extract needed row
    matches = soup.find_all('div', class_ = 'footballbox')

    home = []
    score = []
    away = []
    for match in matches:
        home.append(match.find('th', class_ = 'fhome').get_text())
        score.append(match.find('th', class_ = 'fscore').get_text())
        away.append(match.find('th', class_ = 'faway').get_text())

    #Organise Data
    dict_results = {'home': home, 'score': score, 'away':away}
    df_WorldCupResults = pd.DataFrame(dict_results)
    df_WorldCupResults['year'] = year
    return df_WorldCupResults

wcresults = [getMatches(year) for year in years]
finalFrame = pd.concat(wcresults, ignore_index = True)

#export to csv

finalFrame.to_csv('AllWorldCupResults.csv', index=False)