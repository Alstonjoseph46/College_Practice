class StringReverser:
    def __init__(self):  # Correct constructor
        self.text = ""

    def get_string(self):
        self.text = input("Enter a string: ")

    def reverse_words(self):
        # Reverse the words (not characters)
        reversed_text = ' '.join(self.text.split()[::-1])
        print("Reversed word-by-word:", reversed_text)


# Call the class and methods
sr = StringReverser()
sr.get_string()
sr.reverse_words()
