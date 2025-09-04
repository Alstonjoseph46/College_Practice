class StringProcessor:
    def __init__(self):  # Fixed double underscore
        self.text = ""

    def get_string(self):
        self.text = input("Enter a string: ")

    def print_string(self):
        print("Uppercase String:", self.text.upper())

    def print_reversed_lowercase(self):
        reversed_text = ' '.join(self.text.split()[::-1])
        print("Reversed Lowercase String:", reversed_text.lower())


sp = StringProcessor()
sp.get_string()
sp.print_string()
sp.print_reversed_lowercase()

sp.get_string()
sp.print_reversed_lowercase