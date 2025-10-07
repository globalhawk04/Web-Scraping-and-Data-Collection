import csv
from PIL import Image
from io import BytesIO
from time import sleep
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import random
import requests
from requests.packages.urllib3.exceptions import InsecureRequestWarning
import socket
import pandas as pd
requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

filename = 'webdata.csv'

'''
results = socket.gethostbyname('https://www.google.com/')
print(results)
'''

#IP_addres = socket.gethostbyname('alec.tamu.edu')
#print("IP Address is:" + IP_addres)

weburl= []
responsecode = []


def get_ip_address(url):
	results = socket.gethostbyname(url)
	print(results)
	print('-----')
	print("IP Address is "+ results)
	return(results)

with open(filename, 'r') as csvfile:
	
    datareader = csv.reader(csvfile)
    for row in datareader:
        websiteurl = row[0]
        print(websiteurl)
        webname = str(row[0])
        http = "https://"
        #print(webname)
        website = http + str(websiteurl)

        headers = {	'Connection': 'keep-alive',
					'Cache-Control': 'max-age=0',
					'Upgrade-Insecure-Requests': '1',
					'User-Agent': 'Chrome/85.0.4183.102 Safari/537.36',}
        try:
	        response = requests.get(website, timeout=.5, headers=headers)
	        #print(response)
	        #print(headers)
	       	#sleep(.5)
	       	x = response
	        weburl.append(website)
	        responsecode.append(x)
        	#get_ip_address(website)
        except Exception as e:
        	print("problem at " + websiteurl + " because of " + str(e))
        	weburl.append(website)
	        responsecode.append(str(e))
        	pass
#print(responsecode)


df1 = pd.DataFrame({"url_name": weburl,'response_code':responsecode})
index = str(responsecode)
df1.to_csv('https_collected_web_data_5msec_timeout.csv') 
'''       	

		except Exception as e:
			print(str(e))
			#print(websiteurl)
			pass
headers = {	'Connection': 'keep-alive',
			'Cache-Control': 'max-age=0',
			'Upgrade-Insecure-Requests': '1',
			'User-Agent': 'Chrome/85.0.4183.102 Safari/537.36',}
response = requests.get('https://www.google.com/', headers=headers)
print(response)

''' 



'''
import requests

headers = {
    'Connection': 'keep-alive',
    'Cache-Control': 'max-age=0',
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4183.102 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9',
    'Accept-Language': 'tr-TR,tr;q=0.9',
}

response = requests.get('http://178.32.46.165/', headers=headers, verify=False)
print(response)
'''