import requests
from bs4 import BeautifulSoup
import webbrowser
import os
 
 #find urls on a website
url = 'https://tamu.edu/'
reqs = requests.get(url)
#print(reqs)

soup = BeautifulSoup(reqs.text, 'html.parser')
x = []
urls = []

f = open("finding.txt", "w")
for link in soup.find_all('head'):
    print(link)
    x.append(link)
    data = link
    f.write(str(data))
    f.write("\n")
    #print(link.get('href'))

    '''
    for gtag in link.find_all('noscript'):
        print(url,gtag)
        x.append(link)
        data = link
        f.write(str(data))
        f.write("\n")
'''


#print(x)
    #x = link.get('href')
#open all urls in a browser
    #webbrowser.open_new_tab('https://artsci.tamu.edu/'+str(x))
'''
#put URLs in a file 
urls = url
grab = requests.get(urls)
soup = BeautifulSoup(grab.text, 'html.parser')
data = ''
 '''
# opening a file in write mode



