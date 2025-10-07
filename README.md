Web Scraping and Data Collection Scripts

This repository contains a collection of Python scripts designed for various web scraping and data gathering tasks. These tools are built to extract information from websites, check web page statuses, and collect textual data for further analysis.

Table of Contents

Description

Scripts Included

Prerequisites

Usage

Disclaimer

Description

The scripts in this repository serve different purposes, from scraping content from a blog to systematically checking the status of a list of URLs. Each script is a standalone tool that can be adapted for specific data collection needs. The primary goal is to automate the process of gathering data from the web.

Scripts Included

Here is a breakdown of the scripts available in this repository:

1. contact_info.py

Purpose: Scrapes all text paragraphs from the pages of Seth Godin's blog.

Functionality: It iterates through a specified range of pages on the blog, extracts the content within <p> tags, and appends it to a CSV file named camall.csv. It includes a small delay between requests to be respectful to the server.

Dependencies: BeautifulSoup, requests (implicitly via urllib).

2. fun_with_tags.py

Purpose: Extracts the entire <head> section from a given URL.

Functionality: This script sends a request to a specified URL (https://tamu.edu/ in the example) and uses BeautifulSoup to find and print the <head> tag and its contents. The output is also saved to a file named finding.txt. This is useful for analyzing metadata, linked stylesheets, and tracking scripts like Google Analytics.

Dependencies: BeautifulSoup, requests.

3. web_data.py

Purpose: Checks the HTTP response status for a list of URLs.

Functionality: Reads a list of URLs from a source CSV file (webdata.csv). It then makes an HTTP GET request to each URL, capturing the response code (e.g., 200 for success, 404 for not found) or any connection errors. The results, including the URL and its status, are saved to a new CSV file.

Dependencies: requests, pandas, selenium.

4. nltk_klotz.py

Purpose: Scrapes the full text content from a list of websites.

Functionality: This script reads a list of URLs from a CSV file (data_cision.csv). For each URL, it fetches the webpage, parses the HTML, and extracts all visible text. This raw text is then appended to a Python list, making it suitable for natural language processing (NLP) tasks.

Dependencies: BeautifulSoup, requests.

5. toxic_backlink_finder.py

Purpose: Audits a list of backlinks to check their status and gather associated metadata.

Functionality: Designed to work with a CSV export from a backlink audit tool (like SEMrush), this script crawls each source URL to verify if it's live. It captures the HTTP response code and logs any errors (e.g., timeout, SSL error). It saves the status along with other data like Page Title, Toxic Score, and Anchor Text into a new CSV file.

Dependencies: requests, pandas.

Prerequisites

To run these scripts, you will need Python 3 installed. You will also need to install the following libraries. You can install them using pip:

code
Bash
download
content_copy
expand_less
pip install beautifulsoup4
pip install requests
pip install pandas
pip install selenium
Usage

Clone the repository:

code
Bash
download
content_copy
expand_less
git clone https://github.com/your-username/web-scraping-and-data-collection.git
cd web-scraping-and-data-collection

Prepare your input files:

For scripts like web_data.py and toxic_backlink_finder.py, make sure you have the required input CSV file (e.g., webdata.csv) in the same directory. The file should contain the URLs you want to process.

Modify the script (if necessary):

Open the script you want to use and modify any hardcoded variables, such as file names or URLs, to fit your needs.

Run the script from your terminal:

code
Bash
download
content_copy
expand_less
python toxic_backlink_finder.py
Disclaimer

When using these scripts, please be responsible and ethical.

Check robots.txt: Always check the robots.txt file of a website before scraping to ensure you are allowed to access its content.

Respect Terms of Service: Abide by the website's terms of service.

Rate Limiting: Do not send too many requests in a short period. Implement delays (time.sleep()) in your loops to avoid overwhelming the server.

These scripts are intended for educational purposes and for gathering public data in a responsible manner. The user assumes all responsibility for their use.
