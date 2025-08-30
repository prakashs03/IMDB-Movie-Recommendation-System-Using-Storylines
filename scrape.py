import os, time, random
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Path to your ChromeDriver
service = Service("C:/Users/Admin/Desktop/Prakash/IMDB StoryLine/chromedriver.exe")

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
# Comment this out if you want to see the browser
# options.add_argument("--headless=new")

driver = webdriver.Chrome(service=service, options=options)

def scrape_imdb_movies(url, max_movies=50):
    driver.get(url)

    # wait until movie cards load
    try:
        WebDriverWait(driver, 20).until(  # increased from 15s to 20s
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "a.ipc-title-link-wrapper"))
        )
        print(" Movie links loaded")
    except:
        print(" Timeout: no movie links found")
        return

    # collect movie links
    movie_links = driver.find_elements(By.CSS_SELECTOR, "a.ipc-title-link-wrapper")
    links = [m.get_attribute("href") for m in movie_links if "/title/" in m.get_attribute("href")]
    links = list(dict.fromkeys(links))  # remove duplicates
    print(f"Found {len(links)} links")

    movies = []
    for i, link in enumerate(links[:max_movies]):
        driver.get(link)
        time.sleep(3 + random.random())  # slightly longer delay for stability

        try:
            # movie title
            title = driver.find_element(By.TAG_NAME, "h1").text.strip()

            # storyline (try multiple selectors)
            storyline = ""
            try:
                storyline = driver.find_element(By.CSS_SELECTOR, "span[data-testid='plot-xl']").text.strip()
            except:
                try:
                    storyline = driver.find_element(By.CSS_SELECTOR, "span[data-testid='plot-l']").text.strip()
                except:
                    pass

            if storyline:
                movies.append({"title": title, "storyline": storyline})
                print(f"Scraped {len(movies)}: {title}")
            else:
                print(f" No storyline for {title}")

        except Exception as e:
            print("Error:", e)
            continue

    # save to CSV
    os.makedirs("data", exist_ok=True)
    df = pd.DataFrame(movies)
    df.to_csv("data/movies_2024.csv", index=False)
    print(f" Saved {len(df)} movies to data/movies_2024.csv")

    return df


if __name__ == "__main__":
    url = "https://www.imdb.com/search/title/?year=2024&title_type=feature"
    scrape_imdb_movies(url, max_movies=50)
    driver.quit()
