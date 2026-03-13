from Connection.connect import *

class Status(Model):
    id = PrimaryKeyField()
    name = CharField(unique=True, max_length=100)

    class Meta:
        database = mysql_db
        # this model uses the "people.db" database


if __name__ == "__main__":
    mysql_db.create_tables([Status])