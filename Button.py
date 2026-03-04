import sys
from PyQt5.QtWidgets import QApplication, QMainWindow,QLabel,QPushButton
from PyQt5.QtGui import QPixmap

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.button = QPushButton("Click Me",self)
        self.label = QLabel("Hello", self)
        self.setGeometry(700,300,500,500)
        self.initUI()
       
    def initUI(self):
        
        self.button.setGeometry(150,200,200,100)
        self.button.setStyleSheet("font-size: 30px;")
        self.button.clicked.connect(self.onClick)

        self.label.setGeometry(150,300,200,100)
        self.label.setStyleSheet("font-size: 50px;")


    def onClick(self):
        self.label.setText("GoodBye")
        

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main() 