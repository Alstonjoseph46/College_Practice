class StringHandler:
    def _init_(self):
        self.user_input = ""

    def accept_string(self):
        self.user_input = input("Enter a string: ")

    def print_string(self):
        print("The string is:", self.user_input.upper())

handler = StringHandler()

handler.accept_string()
handler.print_string()