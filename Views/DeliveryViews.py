from tkinter import *
from tkinter import ttk

from Controllers.OdrersController import OrdersController
from Views.EditView import EditView


class OrderView(Tk):

    def __init__(self):
        super().__init__()
        # конфигурация окна
        self.title("Окно создания заказа")
        self.geometry("1200x800")
        # Раздел создания заказа
        self.order_frame = ttk.Frame(self, borderwidth=1, relief=SOLID, padding=[8, 10])
        self.order_frame.pack(anchor="center", fill =X, padx = 10, pady = 10)
        self.order_title = ttk.Label(self.order_frame, text='Создания нового заказа')
        self.order_title.pack()
        # айди заказа
        self.order = ttk.Label(self.order_frame, text="Введите id заказа")
        self.order.pack(anchor="center")

        # окно ввода айди
        self.order_input = ttk.Entry(self.order_frame)
        self.order_input.pack(anchor="center")
        # Пароль
        self.address = ttk.Label(self.order_frame, text="Адрес")
        self.address.pack(anchor="center")
        # окно ввода ПаролЯ
        self.address_input = ttk.Entry(self.order_frame)
        self.address_input.pack(anchor="center")

        self.id_client = ttk.Label(self.order_frame, text="айди клиента")
        self.id_client.pack(anchor="center")
        self.id_client_input = ttk.Entry(self.order_frame)
        self.id_client_input.pack(anchor="center")

        self.date_delivery = ttk.Label(self.order_frame, text="Дата доставки")
        self.date_delivery.pack(anchor="center")
        self.date_delivery_input = ttk.Entry(self.order_frame)
        self.date_delivery_input.pack(anchor="center")

        self.time_delivery = ttk.Label(self.order_frame, text="Время доставки")
        self.time_delivery.pack(anchor="center")
        self.time_delivery_input = ttk.Entry(self.order_frame)
        self.time_delivery_input.pack(anchor="center")

        self.status = ttk.Label(self.order_frame, text="Статус")
        self.status.pack(anchor="center")
        self.status_input = ttk.Entry(self.order_frame)
        self.status_input.pack(anchor="center")

        self.pay_id = ttk.Label(self.order_frame, text="Способ оплаты")
        self.pay_id.pack(anchor="center")
        self.pay_input = ttk.Entry(self.order_frame)
        self.pay_input.pack(anchor="center")

        # сообщение
        self.message = ttk.Label(self.order_frame)
        self.message.pack(anchor="center")

        # определение кнопки
        self.button = ttk.Button(self.order_frame, text="Создать")
        self.button["command"] = self.button_clicked
        self.button.pack(anchor="center", expand=1)

        #Таблица
        # определяем столбцы
        columns = ("id_delivery","id_client","date_delivery","time_delivery","address","status_id","pay_id")
        self.tree = ttk.Treeview(self, columns=columns, show="headings")
        self.tree.pack(fill=BOTH, expand=1)

        self.table()
        # self.tree.bind("<<TreeviewSelect>>",self.item_selected)

        # определение кнопки
        self.button = ttk.Button(self, text="Обновить таблицу")
        self.button["command"] = self.table
        self.button.pack(anchor="center", expand=1)

    def table(self):

        #Очистить таблицу
        for item in self.tree.get_children():
            self.tree.delete(item)
        delivery = OrdersController.get() # список пользователей (объект)
        list_users = [] # список кортжей с инф-ей о пользователях
        for delivery in delivery:

            list_users.append(
                (delivery.id_delivery,
                 delivery.id_client,
                 delivery.date_delivery,
                 delivery.time_delivery,
                 delivery.address,
                 delivery.status_id,
                 delivery.pay_id)
            )
        self.tree.heading("id_delivery", text="айди заказа")
        self.tree.heading("id_client", text="айди клиент")
        self.tree.heading("date_delivery", text="дата заказа")
        self.tree.heading("time_delivery", text="время заказа")
        self.tree.heading("address", text="адрес")
        self.tree.heading("status_id", text="статус")
        self.tree.heading("pay_id", text="способ оплаты")
        # определяем заголовки

        # добавляем данные
        for person in list_users:
            self.tree.insert("", END, values=person)

    def button_clicked(self):

        self.order = self.order_input.get()
        self.address = self.address_input.get()
        self.id_client = self.id_client_input.get()
        self.date_delivery = self.date_delivery_input.get()
        self.time_delivery = self.time_delivery_input.get()
        self.status = self.status_input.get()
        self.pay_id = self.pay_input.get()


        OrdersController.add(self.order,
                             self.address,
                             self.date_delivery,
                             self.time_delivery, self.status, self.pay_id, self.id_client )
        self.table()


if __name__ == "__main__":
    w = OrderView()
    w.mainloop()