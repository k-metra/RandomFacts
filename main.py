from bs4 import BeautifulSoup
import requests
import random

# lol aint doing URL
# too cliche
UNIFIED_RESOURCE_LOCATOR = 'https://www.thefactsite.com/1000-interesting-facts/'

def scrape_facts():
    resp = requests.get(UNIFIED_RESOURCE_LOCATOR)
    respText = BeautifulSoup(resp.text, 'html.parser')

    # this is called list comprehension in python
    # [EXPRESSION for ITEM in LIST if CONDITION]
    facts = [p.get_text(strip=True) for p in respText.select(".list") if p.get_text(strip=True)]

    return facts

def main():
    while True:
        option = input("Would you like a random fact? [Y]es/[N]o: ")

        if option.lower() == "y":
            facts = scrape_facts()

            selected_fact = facts[random.randint(0, len(facts) - 1)]

            print(selected_fact)
        elif option.lower() == "n":
            break
        else:
            print("Invalid option. Please try again.")


main()