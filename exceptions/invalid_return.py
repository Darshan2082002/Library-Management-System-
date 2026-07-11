class InvalidReturnException(Exception):

    def __init__(self):
        super().__init__("Book is already available.")