from peewee import *
#функция подключения к БД

mysql_db = MySQLDatabase('RobulA86_Dilivery',
                             user='RobulA86',
                             password='RobulA86',
                             host='10.11.13.115',
                             port=3306)
if __name__ == "__main__":
    mysql_db.connect()