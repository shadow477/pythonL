import random
import requests
from bs4 import BeautifulSoup
import logging
import time
from urllib.parse import quote_plus
import re

# URLs
amazon = 'https://www.amazon.ca/s?k='
ebay = 'https://www.ebay.ca/sch/i.html?_from=R40&_nkw='
newegg = 'https://www.newegg.ca/p/pl?d='

def get_random_user_agent():
    user_agents = [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.0.2 Safari/605.1.15',
        'Mozilla/5.0 (Linux; Android 10; Pixel 3 XL) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Mobile Safari/537.36'
    ]
    return random.choice(user_agents)

def get_realistic_headers():
    headers = {
        'User-Agent': get_random_user_agent(),
        'Accept-Language': 'en-US,en;q=0.9',
        'Connection': 'keep-alive',
        'Referer': 'https://www.google.com/'
    }
    return headers

def request(url, retries=5):
    for i in range(retries):
        header = get_realistic_headers()
        try:
            response = requests.get(url, headers=header, timeout=10)
            if response.status_code == 200:
                return response
            elif response.status_code == 503:
                time.sleep(2 ** i)
        except requests.RequestException as e:
            logging.error(f"Request failed: {e}")
            time.sleep(2 ** i)
    return None

def scrape_products(search_query, link):
    url = f"{link}{quote_plus(search_query)}"
    response = request(url)
    if not response:
        return []

    soup = BeautifulSoup(response.content, 'html.parser')
    products = []
    
    if 'amazon' in link:
        product_elements = soup.find_all('div', {'data-component-type': 's-search-result'})
        for product in product_elements:
            try:
                title = product.h2.text.strip()
                price_whole = product.find('span', 'a-price-whole')
                price_fraction = product.find('span', 'a-price-fraction')
                
                if price_whole and price_fraction:
                    price = f"{price_whole.text}.{price_fraction.text}"
                else:
                    price = "N/A"

                # Debugging info
                print(f"Amazon Product Title: {title}")
                print(f"Amazon Product Price: {price}")
                
                products.append({'Title': title, 'Price': price})
            except Exception as e:
                logging.error(f"Error parsing Amazon product: {e}")

    elif 'ebay' in link:
        product_elements = soup.find_all('li', {'class': 's-item'})
        for product in product_elements:
            try:
                title = product.find('span', {'role': 'heading'}).text.strip()
                price = product.find('span', {'class': 's-item__price'}).text.strip() if product.find('span', {'class': 's-item__price'}) else "N/A"

                # Debugging info
                print(f"eBay Product Title: {title}")
                print(f"eBay Product Price: {price}")

                products.append({'Title': title, 'Price': price})
            except Exception as e:
                logging.error(f"Error parsing eBay product: {e}")

    elif 'newegg' in link:
        product_elements = soup.find_all('div', {'class': 'item-container'})
        for product in product_elements:
            try:
                title = product.find('a', {'class': 'item-title'}).text.strip()
                price_element = product.find('li', {'class': 'price-current'})
                
                if price_element:
                    price_whole = price_element.find('strong').text if price_element.find('strong') else ""
                    price_fraction = price_element.find('sup').text if price_element.find('sup') else ""
                    price = f"{price_whole}.{price_fraction}" if price_whole and price_fraction else "N/A"
                else:
                    price = "N/A"

                # Debugging info
                print(f"Newegg Product Title: {title}")
                print(f"Newegg Product Price: {price}")

                products.append({'Title': title, 'Price': price})
            except Exception as e:
                logging.error(f"Error parsing Newegg product: {e}")
    return products 

def sanitize_price(price):
    if price != "N/A":
        try:
            return float(re.sub(r'[^\d.]', '', price))
        except ValueError:
            return float('inf')
    return float('inf')

def display_and_sort(products):
    if not products:
        print("No products found.")
        return

    for product in products:
        product['Price'] = sanitize_price(product['Price'])

    products = sorted(products, key=lambda x: x['Price'])
    for product in products:
        print(f"Title: {product['Title']}, Price: {product['Price'] if product['Price'] != float('inf') else 'N/A'}")

def user_interface():
    print(r'''
  /$$$$$$$  /$$$$$$$  /$$$$$$  /$$$$$$   /$$$$$$   /$$$$$$   /$$$$$$ 
 /$$_____/ /$$_____/ /$$__  $$|____  $$ /$$__  $$ /$$__  $$ /$$__  $$
|  $$$$$$ | $$      | $$  \__/ /$$$$$$$| $$  \ $$| $$$$$$$$| $$  \__/
 \____  $$| $$      | $$      /$$__  $$| $$  | $$| $$_____/| $$      
 /$$$$$$$/|  $$$$$$$| $$     |  $$$$$$$| $$$$$$$/|  $$$$$$$| $$      
|_______/  \_______/|__/      \_______/| $$____/  \_______/|__/      
                                       | $$                          
                                       | $$                          
                                       |__/                          
''')
    print("ENTER NUMBER: ")
    print("1. Ebay\n2. Amazon\n3. Newegg\n4. EXIT")
    
    while True:
        choice = input("Choice: ")
        if choice == "1":
            link, name = ebay, "eBay"
            break
        elif choice == "2":
            link, name = amazon, "Amazon"
            break
        elif choice == "3":
            link, name = newegg, "Newegg"
            break
        elif choice == "4":
            exit()
        else:
            print("Invalid option. Try again.")

    search_query = input(f"Enter product you want to search for on {name}: ").strip()
    if not search_query:
        print("Invalid search.")
        return

    print("Scraping data, please wait...")
    page = 1
    while True:
        current_link = f"{link}{quote_plus(search_query)}&page={page}"
        products = scrape_products(search_query, current_link)
        
        if products:
            display_and_sort(products)
        else:
            print("No products found on this page.")
            break

        next_page = input("Go to the next page? (Y/N): ").strip().lower()
        if next_page != 'y':
            break
        page += 1

if __name__ == "__main__":
    user_interface()