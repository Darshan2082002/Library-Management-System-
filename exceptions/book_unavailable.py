class BookUnavailableException(Exception):

    def __init__(self, title):
        super().__init__(f"'{title}' is currently issued.")