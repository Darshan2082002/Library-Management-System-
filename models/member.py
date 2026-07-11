class Member:

    def __init__(self, member_id, name, email, phone):
        self.member_id = member_id
        self.name = name
        self.email = email
        self.phone = phone

    def __str__(self):
        return (
            f"Member ID : {self.member_id}\n"
            f"Name      : {self.name}\n"
            f"Email     : {self.email}\n"
            f"Phone     : {self.phone}"
        )