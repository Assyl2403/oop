import sys
from abc import ABC, abstractmethod
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QTextEdit, QLabel )



class WindowBuilder(ABC):

    @abstractmethod
    def reset(self):
        pass

    @abstractmethod
    def set_title(self, title: str):
        pass

    @abstractmethod
    def add_menu(self, name: str, actions: list[str]):
        pass

    @abstractmethod
    def add_toolbar(self, actions: list[str]):
        pass

    @abstractmethod
    def set_central(self, widget: QWidget):
        pass

    @abstractmethod
    def add_status_bar(self, text: str):
        pass

    @abstractmethod
    def get_result(self) -> QMainWindow:
        pass

class QtWindowBuilder(WindowBuilder):

    def reset(self):
        self.window = QMainWindow()

    def set_title(self, title):
        self.window.setWindowTitle(title)

    def add_menu(self, name, actions):
        menu = self.window.menuBar().addMenu(name)

        for action in actions:
            menu.addAction(action)

    def add_toolbar(self, actions):
        toolbar = self.window.addToolBar("Құралдар")

        for action in actions:
            toolbar.addAction(action)

    def set_central(self, widget):
        self.window.setCentralWidget(widget)

    def add_status_bar(self, text):
        self.window.statusBar().showMessage(text)

    def get_result(self):
        return self.window

class WindowDirector:

    def __init__(self, builder):
        self.builder = builder

    def make_editor(self):
        self.builder.reset()

        self.builder.set_title("Мәтін редакторы")

        self.builder.add_menu("Файл", ["Ашу", "Сақтау", "Шығу"])
        self.builder.add_menu("Түзету", ["Көшіру", "Қою"])

        self.builder.add_toolbar(["Ашу", "Сақтау"])

        text = QTextEdit()
        self.builder.set_central(text)

        self.builder.add_status_bar("Дайын")

        return self.builder.get_result()

    def make_viewer(self):
        self.builder.reset()

        self.builder.set_title("Қарау терезесі")

        self.builder.add_menu("Файл", ["Ашу", "Шығу"])

        label = QLabel("Қарау терезесі")
        self.builder.set_central(label)

        return self.builder.get_result()

if __name__ == "__main__":

    app = QApplication(sys.argv)

    builder = QtWindowBuilder()
    director = WindowDirector(builder)

    editor = director.make_editor()
    viewer = director.make_viewer()

    editor.show()
    viewer.show()

    sys.exit(app.exec())


    