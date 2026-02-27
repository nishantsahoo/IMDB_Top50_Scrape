import sys
from bs4 import BeautifulSoup
from tqdm import tqdm
import datetime
import requests
import os

dataset_location = os.path.realpath(os.path.join(os.path.dirname(__file__), "DataSets"))
current_year = int(datetime.datetime.now().year)
headers= {'User-agent': 'Mozilla/5.0'}
input_year = int(input("Please enter start year (eg. 2016): "))
if input_year > current_year:
    print("No movie is recorded in year %i yet!!" % (input_year))
else:
    for year in tqdm(range(input_year, current_year+1)):
        sys.stdout = open(os.path.join(dataset_location,"IMDB_Top50_" + str(year) + '.txt'), 'w+')
        url = f"https://www.imdb.com/search/title?release_date={year},{year}&title_type=feature&count=50"
        my_headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36'
}
        response = requests.get(url,headers=my_headers)
        soup = BeautifulSoup(response.text, "html.parser")
        article = soup.find('ul', attrs={'class': 'ipc-metadata-list'}).find('h3')
        lister_list_contents = soup.find('li', attrs={'class': 'ipc-metadata-list-summary-item'})
        i = 1
        movieList = soup.find_all('li', attrs={'class': 'ipc-metadata-list-summary-item'})
        for div_item in tqdm(movieList):

            header = div_item.find_all('h3', attrs={'class': 'ipc-title__text'})
            print ('Movie: ' + str(header[0].text))
            i += 1
