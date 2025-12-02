#SCRAPING DATA FROM ALL PREVIOUS WORLD CUPS
from bs4 import BeautifulSoup
import requests
import pandas as pd
from string import ascii_uppercase as alphabet
years = [2017, 2019, 2021, 2023]

#AFCON HISTORY
def getMatches(year):
    url = f'https://en.wikipedia.org/wiki/{year}_Africa_Cup_of_Nations'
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

#finalFrame.to_csv('AfconResults.csv', index=False)

#fixtures

# fixtures = getMatches(2025)
# fixtures.to_csv('Afcon2025Fixtures.csv', index=False)

#QUALIFYING HISTORY 2025
def getQualifiers(group):
    url = f'https://en.wikipedia.org/wiki/2025_Africa_Cup_of_Nations_qualification_Group_{group}'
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
    df_WorldCupResults['group'] = group
    return df_WorldCupResults

groups = []
for letter in range(0,12,1):
    groups.append(alphabet[letter])
qr = [getQualifiers(group) for group in groups]
qualresults = pd.concat(qr, ignore_index = True)
qualresults.to_csv('AfconualifyingResults2025.csv', index = False)