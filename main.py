from urllib.parse import urljoin

from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from datetime import datetime
from bs4 import BeautifulSoup
import os
import requests

def driver_initialize(headless=True):
    options = Options()
    if headless:
        options.add_argument('--headless')
    driver = webdriver.Firefox(options=options)
    driver.set_window_size(1920, 1080)
    return driver

def setup_output(url):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
    log_dir = os.path.join(os.getcwd(), "logs")
    os.makedirs(log_dir, exist_ok=True)
    path = os.path.join(os.getcwd(), "logs", f"log-{timestamp}.txt")
    log_file = open(f"{path}","w")
    return  log_dir, log_file


def log_and_print(log_file,message):
    timestamp = datetime.now().strftime("%H:%M:%S")
    message = f"[{timestamp}] | {message}"
    print(message)
    log_file.write(message+"\n")

def for_broken_links(soup, log_file):
    broken_count = 0
    log_and_print(log_file,"*---------------------------------LINKS---------------------------------*")
    A = soup.find_all('a')
    log_and_print(log_file, f"Total Links found: {len(A)}")
    log_and_print(log_file, "Started the search >have patience please<")
    seen = set()
    for a in A:
        link = a.get('href')
        if link in seen:
            continue
        seen.add(link)
        if check_link_status(link, log_file):
            broken_count += 1

    log_and_print(log_file, f"Total Suspected Links: {broken_count}\n")

def for_broken_images(soup ,log_file, url):
    broken_count = 0
    log_and_print(log_file, "*---------------------------------IMAGES---------------------------------*")
    images = soup.find_all('img')
    log_and_print(log_file, f"Total Images Found: {len(images)}")
    log_and_print(log_file, "Started the search >have patience please<")
    seen = set()
    for img in images:
        link = img.get('src')
        if link in seen:
            continue
        seen.add(link)
        if check_link_status(link, log_file, base_url=url):
            broken_count += 1

    log_and_print(log_file, f"Total Suspected Images: {broken_count}\n")

def check_link_status(link, log_file, base_url = None):

    if link is None:
        return False

    if base_url is not None:
        link = urljoin(base_url, link)

    if link.startswith('http'):
        try:
            response = requests.head(link, allow_redirects=True,timeout=5)
            if response.status_code >= 400:
                response = requests.get(link, allow_redirects=True,timeout=5)
                if response.status_code == 403:
                    log_and_print(log_file, f"Restricted ({response.status_code}) | {link}")
                    return False
                elif response.status_code == 999:
                    log_and_print(log_file, f"Blocked by Website  ({response.status_code}) | {link}")
                    return False
                else:
                    log_and_print(log_file, f"BROKEN ({response.status_code}) | {link}")
                    return True
            if response.status_code >= 300:
                log_and_print(log_file, f"Redirected ({response.status_code}) | {link}")
                return False
        except requests.exceptions.RequestException as e:
            log_and_print(log_file, f"ERROR:{e} | {link}")
    return False

def parser(driver, url):
    driver.get(url)
    html = driver.page_source
    soup = BeautifulSoup(html, "lxml")
    return soup

if __name__ == "__main__":
    driver = driver_initialize()
    URL = input("Enter URL: ")
    log_dir, log_file = setup_output(URL)
    soup = parser(driver, URL)
    try:
        for_broken_links(soup, log_file)
        for_broken_images(soup, log_file, URL)
    finally:
        driver.quit()
        log_file.close()

