from Models.Delivery import *


class OrdersController:

    @classmethod
    def add(cls,id_delivery,id_client,date_delivery,time_delivery,address,status_id,pay_id):
        Delivery.create(id_delivery=id_delivery,
                     id_client = id_client,
                     date_delivery = date_delivery,
                     time_delivery = time_delivery,
                     address =address,
                     status_id = status_id,
                     pay_id =pay_id )
    @classmethod
    def get(cls):
        return Delivery.select()

    @classmethod
    def update(cls,user_id,old_password,new_password):
        """
        Метод обновления пароля
        :param user_id:id пользователя
        :param old_password:Старый пароль
        :param new_password:Новый пароль
        :return:
        """

        user = Delivery.get_by_id(user_id)

        if user.password == old_password:

            Delivery.update({
                Delivery.password:new_password,
                Delivery.first_auth:False,
            }).where(Delivery.id == user_id).execute()
            return True
        else:

            return False


    @classmethod
    def show_login(cls, id_delivery):
        return Delivery.get_or_none(Delivery.id_delivery==id_delivery)


if __name__ == "__main__":
    print(OrdersController.get())