from repository.member_repository import MemberRepository


class MemberService:

    def __init__(self, repository: MemberRepository):
        self.repository = repository

    def register_member(self, member):
        self.repository.add(member)

    def remove_member(self, member_id):
        self.repository.remove(member_id)

    def get_member(self, member_id):
        return self.repository.get(member_id)

    def get_all_members(self):
        return self.repository.get_all()