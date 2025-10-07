import csv
from csv import writer
import requests
from bs4 import BeautifulSoup
import webbrowser
import os
import time
#file of urls that you are using
filename = 'data_cision.csv'

#need empty global list to append to.  This creates one giant list of things you are scrolling
#scrolling through
x = []
y = []

#Opening the file and reading it
with open(filename, 'r', encoding='utf-8-sig') as csvfile:
    datareader = csv.reader(csvfile)
    for row in datareader:
        try:
            websiteurl = row[0]
            print(websiteurl)
            y.append(websiteurl)
            url = websiteurl
            reqs = requests.get(url)
            soup = BeautifulSoup(reqs.text, 'html.parser')
            txt = soup.get_text() 
            x.append(txt)
            #time.sleep(.5)
        except Exception as e:
            print(e)
            pass
print('there are this many websites in this request' , len(y))
