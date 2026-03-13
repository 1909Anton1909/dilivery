from tkinter import *
from tkinter import ttk

from Controllers.OdrersController import OrdersController



class EditView(Tk):
    def __init__(self,delivery_id):
        super().__init__()
        self.delivery_id = delivery_id
        #Получить пользователя
        self.delivery = OrdersController.show_login(self.delivery_id)
        # конфигурация окна
        self.title(f"Редактирование пользователя {self.delivery.fullname}")
        self.geometry("900x500")

        # Старый логин
        self.new_order = ttk.Label(self, text="Введите новый айди заказ")
        self.new_order.pack(anchor="center")
        # окно ввода новый логин
        self.new_order_input = ttk.Entry(self)
        self.new_order_input.pack(anchor="center")

        # Новый Пароль
        self.new_address = ttk.Label(self, text="Введите новый адрес")
        self.new_address.pack(anchor="center")
        # окно ввода нового адреса
        self.new_address_input = ttk.Entry(self)
        self.new_address_input.pack(anchor="center")




        # Новый Пароль
        self.new_id_client = ttk.Label(self, text="Введите новый id_client")
        self.new_id_client.pack(anchor="center")
        # окно ввода нового адреса
        self.new_id_client_input = ttk.Entry(self)
        self.new_id_client_input.pack(anchor="center")




        # Новый Пароль
        self.new_date_delivery = ttk.Label(self, text="Дата доставки")
        self.new_date_delivery.pack(anchor="center")
        # окно ввода нового адреса
        self.new_date_delivery_input = ttk.Entry(self)
        self.new_date_delivery_input.pack(anchor="center")



        # Новый Пароль
        self.new_time_delivery = ttk.Label(self, text="Время доставки")
        self.new_date_delivery.pack(anchor="center")
        # окно ввода нового адреса
        self.new_time_delivery_input = ttk.Entry(self)
        self.new_time_delivery_input.pack(anchor="center")


        self.new_status = ttk.Label(self, text="Статус")
        self.new_status.pack(anchor="center")
        # окно ввода нового адреса
        self.new_status_input = ttk.Entry(self)
        self.new_status_input.pack(anchor="center")

        self.new_pay_id = ttk.Label(self, text="Способ оплаты")
        self.new_pay_id.pack(anchor="center")
        # окно ввода нового адреса
        self.new_pay_id_input = ttk.Entry(self)
        self.new_pay_id_input.pack(anchor="center")

        # сообщение
        self.message = ttk.Label(self)
        self.message.pack(anchor="center")

        # определение кнопки
        self.button = ttk.Button(self, text="Изменить")
        self.button["command"] = self.button_clicked
        self.button.pack(anchor="center", expand=1)
        # определение кнопки




    def button_clicked(self):
        # Добавить метод авторизация
        # Если метод вернёт True - сообщение
        # Если метод вернёт False - сообщение
        self.order = self.new_order.get()
        self.address = self.address_input.get()
        self.id_client = self.id_client_input.get()
        self.date_delivery = self.date_delivery_input.get()
        self.time_delivery = self.time_delivery_input.get()
        self.status = self.status_input.get()
        self.pay_id = self.pay_input.get()
        if self.log != "":
            OrdersController.update_all(self.user.id, login = self.log)
        if self.pas != "":
            OrdersController.update_all(self.user.id, password = self.pas)

        self.destroy()
