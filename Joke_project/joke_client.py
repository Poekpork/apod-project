# This file is in charge of making requests to the API server

import requests
from joke import Joke
import json

class JokeClient:
    def __init__(self):
        self.url = "https://icanhazdadjoke.com/"
        self.headers = {
            "Accept": "application/json",
           "User-Agent": "My Joke App (for school)"
        }

    def get_joke(self):
        try:
            response = requests.get(self.url, headers=self.headers, timeout=8)
            response.raise_for_status()
            json_response = response.json()
            joke_object = Joke.from_json(json_response)
            return joke_object

        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
            raise RuntimeError("Can't reach the joke server right now. Check internet?")
        except requests.exceptions.HTTPError:
            raise RuntimeError("The joke server is having a bad day. Try again later!")
        except requests.RequestException as e:
            raise RuntimeError(f"API request failed: {e}")


    def search_jokes(self, term, limit=5):
        search_url = f"{self.url}/search?term={term}&limit={str(limit)}"
        response = requests.get(search_url, headers=self.headers, timeout=8)
        results = response.json()
        jokes = []
        for result in results['results']:
            joke_object = Joke.from_json(result)
            jokes.append(joke_object)
        return jokes

if __name__ == "__main__":
    bob = JokeClient()
    joke = bob.get_joke()
    print(joke.summary())
    word = bob.search_jokes("cat")
