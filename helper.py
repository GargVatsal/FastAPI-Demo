from contextlib import contextmanager
import psycopg

class Database:

    def __init__(self, connection_string):
        self.connection_string = connection_string
        self.dbheaders:list | None = None

    @contextmanager
    def create_connection(self):
        with psycopg.connect(self.connection_string) as conn:
            yield conn

    def execute(self, *args):
        query = args[0]
        param = None
        if len(args) > 1:
            param = args[1]
        with self.create_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(query, param)
                if cursor.description is not None:
                    self.dbheaders = [header.name for header in cursor.description]
                try:
                    return cursor.fetchall()
                except:
                    return []


def execute_db_query(*args):
    db = Database("dbname=fastapi_1_db user=postgres password=Landis@123")
    result = db.execute(*args)
    return result

