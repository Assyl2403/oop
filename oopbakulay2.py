import sys
from abc import ABC, abstractmethod
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QTextEdit, QLabel

class WindowBuilder(ABC):
    @abstractmethod
    def reset(self): ...
    
    @abstractmethod
    def set_title(self, title: str): ...
    
    @abstractmethod
    def add_menu(self, name: str, actions: list[str]): ...
    
    @abstractmethod
    def add_toolbar(self, actions: list[str]): ...
    
    @abstractmethod
    def set_central(self, widget: QWidget): ...
    
    @abstractmethod
    def add_status_bar(self, text: str): ...
    
    @abstractmethod
    def get_result(self) -> QMainWindow: ...

# --- осы жерге өз кодыңызды жазыңыз ---

class QtWindowBuilder(WindowBuilder):
    """WindowBuilder интерфейсін PyQt6 арқылы жүзеге асыратын нақты класс"""
    def __init__(self):
        self.window = None

    def reset(self):
        self.window = QMainWindow()
        # Мәзірлер мен құралдар панелін тазалау үшін (қайта құру кезінде)
        self.window.setMenuBar(None)
        self.window.setStatusBar(None)

    def set_title(self, title: str):
        self.window.setWindowTitle(title)

    def add_menu(self, name: str, actions: list[str]):
        menu_bar = self.window.menuBar()
        menu = menu_bar.addMenu(name)
        for action in actions:
            menu.addAction(action)

    def add_toolbar(self, actions: list[str]):
        toolbar = self.window.addToolBar("Құралдар")
        for action in actions:
            toolbar.addAction(action)

    def set_central(self, widget: QWidget):
        self.window.setCentralWidget(widget)

    def add_status_bar(self, text: str):
        self.window.statusBar().showMessage(text)

    def get_result(self) -> QMainWindow:
        return self.window


class WindowDirector:
    """Терезелерді құру тәртібін басқаратын класс"""
    def __init__(self, builder: WindowBuilder):
        self._builder = builder

    def make_editor(self):
        """Мәтін редакторының терезесін құрастыру"""
        self._builder.reset()
        self._builder.set_title("Мәтін редакторы")
        
        # Мәзірлерді қосу
        self._builder.add_menu("Файл", ["Ашу", "Сақтау", "Шығу"])
        self._builder.add_menu("Түзету", ["Көшіру", "Қою"])
        
        # Құралдар панелі
        self._builder.add_toolbar(["Ашу", "Сақтау"])
        
        # Орталық виджет
        text_edit = QTextEdit()
        self._builder.set_central(text_edit)
        
        # Күй жолағы
        self._builder.add_status_bar("Дайын")
        
        return self._builder.get_result()

    def make_viewer(self):
        """Қарау терезесін құрастыру"""
        self._builder.reset()
        self._builder.set_title("Қарау терезесі")
        
        # Тек "Файл" мәзірі
        self._builder.add_menu("Файл", ["Ашу", "Шығу"])
        
        # Орталық виджет
        label = QLabel("Бұл қарау терезесі")
        self._builder.set_central(label)
        
        # Құралдар панелі мен күй жолағы ЖОҚ (тапсырма шарты бойынша)
        
        return self._builder.get_result()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    
    # --- екі терезені құрып, көрсетіңіз ---
    builder = QtWindowBuilder()
    director = WindowDirector(builder)
    
    # 1. Мәтін редакторын құру және көрсету
    editor_window = director.make_editor()
    editor_window.show()
    
    # 2. Қарау терезесін құру және көрсету
    viewer_window = director.make_viewer()
    viewer_window.show()
    
    sys.exit(app.exec())