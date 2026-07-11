class DuplicateMemberException(Exception):

    def __init__(self, member_id):
        super().__init__(f"Member '{member_id}' already exists.")