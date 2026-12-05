class DataBase:
    def connect(selft):
        return "Conectado a la base de datos"

class UserRepository:
    def __init__(self, db: DataBase):
        self.db = db

    def get_user(self, user_id: int):
        return {
            "id": user_id,
            "name": "Ricardo Carvajal",
            "db": self.db
        }

class UserService:
    def __init__(self, repo: UserRepository):
        self.repo_user = repo

    def get_information(self, user_id: int):
        return self.repo_user.get_user(user_id)

class Container:
    def __init__(self):
        self._registry = {}

    def registry(self, key, factory_func):
        self._registry[key] = factory_func

    def resolve(self, key):
        if key not in self._registry:
            raise ValueError("Dependencia no registrada")
        return self._registry[key](self)

container = Container()

container.registry(DataBase, lambda c: DataBase())
container.registry(UserRepository, lambda c: UserRepository(c.resolve(DataBase)))
container.registry(UserService, lambda c: UserService(c.resolve(UserRepository)))

user_service = container.resolve(UserService)

print(user_service.get_information(1001205))

