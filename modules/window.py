import json
import os
from PyQt6.QtWidgets import QLabel, QMainWindow,QFrame ,QHBoxLayout, QPushButton, QVBoxLayout
import dotenv
import requests
from modules.app import app 
from PyQt6.QtCore import pyqtSignal



class MainWindow(QMainWindow):
    loaded = pyqtSignal()
    def __init__(self):
        super().__init__()

        self.WIDTH_WINDOW = 1024
        self.HEIGHT_WINDOW  = 800

        # получаем обьект экрана
        primary_screen = app.primaryScreen()
        # получаем размеры экрана
        screen_size = primary_screen.size()
        # получаем ширину экрана
        width_screen = screen_size.width()
        # получаем высоту экрана
        height_screen = screen_size.height()


        self.setGeometry(
            (width_screen // 2) - (self.WIDTH_WINDOW // 2), 
            (height_screen // 2) - (self.HEIGHT_WINDOW // 2), 
            self.WIDTH_WINDOW, 
            self.HEIGHT_WINDOW
        )
        self.frame_0 = QFrame(parent= self)
        self.frame_0.setStyleSheet("background-color: pink")
        self.frame_0.setFixedSize(1024,800)
        self.horizonal_layout = QHBoxLayout()
        self.frame_0.setLayout(self.horizonal_layout)

        self.button = QPushButton(parent=self.frame_0)
        self.button.clicked.connect(self.get_data)
        self.loaded.connect(self.show_data)
        


    def show_data(self):
        frame27 = QFrame(parent=self.frame_0)
        frame27.setStyleSheet("background-color: green")
        potujniy_loyaut = QVBoxLayout()
        frame27.setLayout(potujniy_loyaut)
        path = os.path.abspath(os.path.join(__file__, "..", "..", "static", "data.json"))
        with open(path, "r") as file:
            data = json.load(file)
        tempurature = int(data["main"]["temp"])
        # data["weather"][0]["description"]
        label = QLabel(text= f"Еумпература: {tempurature}")
        potujniy_loyaut.addWidget(label)
        self.horizonal_layout.addWidget(frame27)


      
      
    def get_data(self):
        # загружаем файл енв, что бы доставать с него константы
        dotenv.load_dotenv()
        city_name = "Dnipro"
        # os.getenv("название константы") - получаем значение константы с енв файла
        API_key = os.getenv("API_KEY")
        response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_key}&units=metric")
        data = response.json()

        path = os.path.abspath(os.path.join(__file__, "..", "..", "static", "data.json"))

        with open(path, "w") as file:
            json.dump(data, file, indent= 4)
        self.loaded.emit()


main_window = MainWindow()