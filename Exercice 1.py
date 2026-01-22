class StringFoo:
    def __init__(self):
        self.message = ""

    def set_string(self):
        self.message = input("")

    def print_string(self):
        print(f"message = {self.message.upper()}")
message = StringFoo()
message.set_string()
message.print_string()