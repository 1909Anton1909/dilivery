from datetime import datetime

from Connection.connect import *


class Client(Model):
    id = CharField(primary_key=True)
    name = CharField()
    phone = CharField()
    email = CharField()
    address = CharField()
    is_premium = BooleanField()


    class Meta:
        database = mysql_db
        # this model uses the "people.db" database
if __name__ == "__main__":
    mysql_db.create_tables([Delivery])