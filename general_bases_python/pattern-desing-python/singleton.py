class SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwds):
        if cls not in cls._instances:
            instance = super().__call__(*args, **kwds)
            cls._instances[cls] = instance
        return cls._instances[cls]
        
class DataBaseConn(metaclass = SingletonMeta):
    def __init__(self,connection):
        self.connection = connection


db1 = DataBaseConn("Conexion 1")
db2 = DataBaseConn("Conexion 2")
print(db1.connection)
print(db2.connection)
print(db1 is db2)


class SingletonMetaOverwrite(type):
    _instances = {}

    def __call__(cls, *args, **kwds):
        if cls not in cls._instances:
            instance = super().__call__(*args, **kwds)
            cls._instances[cls] = instance
        else:
            instance = cls._instances[cls]
            instance.__init__(*args, **kwds)
        return cls._instances[cls]
        
class DataBaseConnOverwrite(metaclass = SingletonMetaOverwrite):
    def __init__(self,connection):
        self.connection = connection


db1 = DataBaseConnOverwrite("Conexion 1")
db2 = DataBaseConnOverwrite("Conexion 2")
print(db1.connection)
print(db2.connection)
print(db1 is db2)