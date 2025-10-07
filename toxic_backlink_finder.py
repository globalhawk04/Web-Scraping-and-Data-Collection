#ssh -ljustin.houck dmc-analytics.marcomm.tamu.edu
#import csv crawl websites for response codes and catelog errors
#DoItAnalytics2022

import csv
from csv import writer
from time import sleep
import requests
from requests.packages.urllib3.exceptions import InsecureRequestWarning
import socket
import pandas as pd
requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

filename = 'backlink_audit_domains.csv'
#opens the file name and reads
with open(filename, 'r') as csvfile:
    datareader = csv.reader(csvfile)
# these empty lists are created to store appended data 
    weburl= []
    responsecode = []
    errorcode = []
    Page_title = []
    Source_domain = []
    Toxic_score = []
    domain_auth = []
    page_auth = []
    target_url = []
    anchor = []
    anchor_type = []
    link_type = []
    website = []
    for row in datareader:
  #row = 0 because it is reading the very first row on the sheet
        websiteurl = row[2]
        Page_title_0 = row[3]
        Source_domain_0 = row[4]
        Toxic_score_0 = row[10]
        domanain_auth_1 = row[0]
        page_auth_1 = row[1]
        target_url_1 = row[5]
        anchor_1 = row[6]
        anchor_type_1 = row[7]
        link_type_1 = row[8]
        #print(websiteurl)
        #http = "https://"
        #print(webname)
#string the url or it will not pass through
        website =  str(websiteurl)
#created headers so the website server sees the request as a computer not a bot
        headers = {	'Connection': 'keep-alive',
					'Cache-Control': 'max-age=0',
					'Upgrade-Insecure-Requests': '1',
					'User-Agent': 'Chrome/85.0.4183.102 Safari/537.36',}
        try:
#timeout = 1 is the number of seconds to try the server before moving on
	        response = requests.get(website, timeout=15, headers=headers)
	        #response = requests.get(website, headers=headers)
	        #print(response)
	        #print(headers)
	        x = response
	        #sleep(1)
	        print(x)
	        weburl.append(website)
	        responsecode.append(x)
	        #f.write(str(x))
	        errorcode.append('no_error')
	        Page_title.append(Page_title_0)
	        Source_domain.append(Source_domain_0)
	        Toxic_score.append(Toxic_score_0)
	        domain_auth.append(domanain_auth_1 )
	        page_auth.append(page_auth_1)
	        target_url.append(target_url_1)
	        anchor.append(anchor_1)
	        anchor_type.append(anchor_type_1)
	        link_type.append(link_type_1)

        except Exception as e:
        	#print("problem at " + websiteurl + " because of " + str(e))
	        weburl.append(website)
	        responsecode.append(str(e))
	       	errorcode_hazah = (str(e))
	        Page_title.append(Page_title_0)
	        Source_domain.append(Source_domain_0)
	        Toxic_score.append(Toxic_score_0)
	        domain_auth.append(domanain_auth_1 )
	        page_auth.append(page_auth_1)
	        target_url.append(target_url_1)
	        anchor.append(anchor_1)
	        anchor_type.append(anchor_type_1)
	        link_type.append(link_type_1)
	        if 'timeout=30' in errorcode_hazah:
	        	errorcode.append('readout=30')
	        	print('hazahh')
	     
	       	elif 'SSLError' in errorcode_hazah:
	        	print('SSL')
	        	errorcode.append('ssl_error')
	        	
	       	elif 'NewConnection' in errorcode_hazah:
	        	errorcode.append('NewConnection')
	        	print('NewConnection')
	       	else:
	       		errorcode.append('other type of error')
	       		print('Other')
        	
#creating a pd dataframe to store info.  A couple of things to note here:
# - 1 keeping the dataframe inside the loops appends the .csv as the program is running
# doing this is helpful because if the process is killed the .csv represents the last value s0
# so you can start there rather than at the beginning
# - 2 when you create a data frame you have to have values in on each line.  if you dont't then it will throw an error
# for reference look at how the errorcode is ammended at each step so that there is always a value. 
# this was enough of a lesson for me to make notes here :)>
        df1 = pd.DataFrame({'Domain':domain_auth,'Page Auth':page_auth,'Source URL':weburl,'Source Page Title':Page_title,
        			"Source Domain": Source_domain,'Target URL': target_url,'Anchor': anchor,'Anchor Type': anchor_type,
        			'response_code':responsecode,'error':errorcode,'toxic score':Toxic_score})
        index = str(weburl)
        df1.to_csv('rerun_full_toxic_list.csv') 
