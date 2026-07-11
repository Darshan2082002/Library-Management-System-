from interfaces.repository_interface import RepositoryInterface


class MemberRepository(RepositoryInterface):

    def __init__(self):
        self.members = {}

    def add(self, member):
        if member.member_id in self.members:
            raise ValueError("Member already exists.")
        self.members[member.member_id] = member

    def remove(self, member_id):
        if member_id in self.members:
            del self.members[member_id]
        else:
            raise ValueError("Member not found.")

    def get(self, member_id):
        return self.members.get(member_id)

    def get_all(self):
        return list(self.members.values())