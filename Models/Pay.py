from Connection.connect import *

class Pay(Model):
    id = PrimaryKeyField()
    pay = CharField(unique=True, max_length=100)

    class Meta:
        database = mysql_db
        # this model uses the "people.db" database


if __name__ == "__main__":
    mysql_db.create_tables([Pay])