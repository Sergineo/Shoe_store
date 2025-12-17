import sys

from PySide6.QtGui import QIcon
from PySide6.QtWidgets import QApplication

from python.database.load_data import *
from python.present.MainWindow import MainWindow

if __name__ == "__main__":
    if is_empty_data(PickupPoint):
        pickup_address_file()
        print("Загружаем1")
    if is_empty_data(Shoe):
        shoes_file()
        print("Загружаем2")
    if is_empty_data(User):
        user_file()
        print("Загружаем3")
    if is_empty_data(Order):
        order_file()
        print("Загружаем4")

    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon("C:\\Collage\\Modules\\PythonProject\\shoes\\python\\present\\images\\Icon.ico"))
    
    window = MainWindow()
    window.show()
    sys.exit(app.exec())