# This file is to organize code and to make the class Joke.
class Joke: #this is a class (basically blueprint)
    def __init__(self, text): # this is a __init__ which lets you create an class object
        self.text = text # this is an class attribute

    def summary(self): # this lets you return the text properly
        return self.text

    def equals(self, other): # this checks if response from joke its the same as an old response
        return self.text == other.text

    @classmethod # Make the method global so every object in the class can access it.
    def from_json(cls, data): # function
        joke_text = data['joke'] # searches for joke
        return cls( # returns a class object
            text=joke_text
        )
