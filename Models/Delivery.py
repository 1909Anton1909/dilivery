from datetime import datetime

from Connection.connect import *
from Models.Status import *
from Models.Pay import *
from Models.Client import *

class Delivery(Model):
    id_delivery = PrimaryKeyField()
    id_client = ForeignKeyField(Client,column_name='id_client')
    date_delivery = DateTimeField(default=False)
    time_delivery = TimeField(default=False)
    address = CharField()
    status_id = ForeignKeyField(Status)
    pay_id = ForeignKeyField(Pay)


    class Meta:
        database = mysql_db
        # this model uses the "people.db" database
if __name__ == "__main__":
    mysql_db.create_tables([Delivery])