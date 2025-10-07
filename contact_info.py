https://en.wikipedia.org/wiki/Le_Canal_Nouvelles


#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Aug 19 14:56:13 2019

@author: j
"""

#creates .csv without pandas 

from urllib.request import Request, urlopen
from bs4 import BeautifulSoup as soup
from csv import writer
import time



for page in range (1,714):

    url = 'https://seths.blog/page'+str(page)+'/'

    req = Request(url , headers={'User-Agent': 'Mozilla/5.0'})
    
    webpage = urlopen(req).read()
    page_soup = soup(webpage, "html.parser")
    
    posts = page_soup.find_all('p')
    #print(posts)
    
    
    
    with open('camall.csv', 'a') as csv_file:
        csv_writer = writer(csv_file)
        headers = ['Story Text']
        csv_writer.writerow(headers)
    
        for p in posts:
            storytext = p.text
            #print(storytext)
            csv_writer.writerow([storytext])
            time.sleep(.1)
        
