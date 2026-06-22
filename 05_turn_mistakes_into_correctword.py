# step 1 importing the required library
from spellchecker import Spellchecker

# step 2 creating the app class
class spellchecker:
    def __init__(self):
        self.spell = Spellchecker()

    def correct_text(self,text):
        words = text.split() #hello world ['hello','world']
        corrected_word = []

        for word in words:
            corrected_word= self.spell.correction(word)
            if corrected_word != word.lower():
                print(f"correcting'{word}' to '{corrected_word}'")
                corrected_word.append(corrected_word)

        # step4 return the correct word
        return ' '.join(corrected_word)
    
    # step 5 running the app
    def run(self):
        print("\n----spell checker---")

        while True:
            text = input('enter text to check for type "exit" to quit')

            if text.lower() == 'exit':
                print("closing the program....")
                break
            corrected_text = self.correct_text(text)
            print(f"corrected Text:{corrected_text}")

# step 6 running the main program
if __name__=="__main__":
    SpellcheckerApp().run()
