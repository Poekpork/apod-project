from flask import Flask, render_template, request
from joke import Joke
from joke_client import JokeClient
import json
from apod import get_apod, get_random, download_image

app = Flask(__name__)  # __name__ is used to let Flask know that this is our main app.
joke_client = JokeClient()



# Landing page route
@app.route("/")  # This is the tag for our landing page.
def index2():
    return render_template("index2.html")


@app.route("/us2")  # This is the tag for our landing page.
def us():
    return render_template("us2.html")

@app.route("/Jokes")
def jokes_page():
    # request a random joke from the joke_client
    joke = joke_client.get_joke()
    favorites = get_jokes_to_file()

    return render_template("jokes.html", current_joke=joke.summary(), favorites=favorites)

@app.route("/save-joke", methods=['POST'])  # This is the tag for our landing page.
def save_joke():
    joke_text = request.form.get("joke_text")
    favorites = get_jokes_to_file()
    new_joke = Joke(joke_text)

    if not any(joke.equals(new_joke) for joke in favorites):
        favorites.append(new_joke)
        store_jokes_to_file(favorites)
        message = "Joke saved to favorites."
    else:
        message = "This joke is already in your favorites."
    try:
        new_current = joke_client.get_joke()
        return render_template("jokes.html", current_joke=new_current.summary(), favorites=favorites, message=message)
    except Exception as e:
        return render_template("jokes.html", current_joke=joke_text, favorites=favorites, message=message)



def get_jokes_to_file():
    try:
        with open("favorites.json", "r") as file:
            jokes = json.load(file)
            return [Joke(j) for j in jokes] # returning a list of joke objects
    except FileNotFoundError:
        return []

def store_jokes_to_file(favorites):
    try:
        with open("favorites.json", "w") as file:
            json.dump([joke.summary() for joke in favorites], file)
    except FileNotFoundError:
        print("skill issue - file not found error")

@app.route("/search", methods=['POST'])  # This is the tag for our landing page.
def search_jokes():
    search_word = request.form.get("search_word", "")
    favorites = get_jokes_to_file()
    current_joke = joke_client.get_joke()
    try:
        found_joke = joke_client.search_jokes(search_word)
        return render_template("jokes.html",
                               search_word=search_word,
                               search_result=found_joke,
                               current_joke=current_joke.summary(),
                               favorites=favorites,
                               )
    except:
        return render_template('jokes.html',
                               search_word=search_word,
                               search_result=[],
                               current_joke="",
                               favorites=[],
                               )

@app.route("/apod")  # This is the tag for our landing page.
def apod_page():
    apod_data = get_apod()

    return render_template("apod.html", apod_data=apod_data)


if __name__ == "__main__":
    app.run(debug=True)
