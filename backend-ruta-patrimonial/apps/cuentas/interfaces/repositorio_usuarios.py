from abc import ABC, abstractmethod


class RepositorioUsuarios(ABC):
    @abstractmethod
    def existe_username(self, username):
        pass

    @abstractmethod
    def existe_email(self, email):
        pass

    @abstractmethod
    def crear(self, username, email, password):
        pass
