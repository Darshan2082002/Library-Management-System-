from abc import ABC, abstractmethod


class RepositoryInterface(ABC):

    @abstractmethod
    def add(self, obj):
        pass

    @abstractmethod
    def remove(self, obj_id):
        pass

    @abstractmethod
    def get(self, obj_id):
        pass

    @abstractmethod
    def get_all(self):
        pass