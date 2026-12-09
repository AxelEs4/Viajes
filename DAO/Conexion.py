import pymysql
from pymysql.cursors import DictCursor


class Conexion:
    def __init__(self, host, user, password, database, port=3306):
        self.db = pymysql.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            port=port,
            charset="utf8mb4",
            cursorclass=DictCursor,
            autocommit=False,
        )
        self.cursor = self.db.cursor()

    def ejecuta_query(self, sql, valores=None):
        if valores is None:
            self.cursor.execute(sql)
        else:
            self.cursor.execute(sql, valores)
        return self.cursor

    def desconectar(self):
        if getattr(self, "db", None):
            self.db.close()

    def commit(self):
        self.db.commit()

    def rollback(self):
        self.db.rollback()
