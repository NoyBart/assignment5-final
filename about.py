from PySide6.QtWidgets import QApplication, QWidget, QLabel
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt


class AboutWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle('About Me')
        self.resize(400,500)
        self.setStyleSheet("background-color: #F3E8FF;")
        
        self.my_name = QLabel('Noy Bart', self)
        self.my_name.setGeometry(20,20,300,30)
        self.my_name.setStyleSheet("font-size: 25px; font-weight: bold ;font:Bradley Hand")

        self.my_mail = QLabel('noybart384@gmail.com', self)
        self.my_mail.setGeometry(25,80,300,30)
        self.my_mail.setStyleSheet("font-size: 20px")


        linkedin_url = "https://www.linkedin.com/in/noy-bart-a22929214?utm_source=share_via&utm_content=profile&utm_medium=member_ios"
        self.my_Linkedin = QLabel(self)
        self.my_Linkedin.setGeometry(25,120,350,30)
        self.my_Linkedin.setText(f'<a href={linkedin_url}>My LinkedIn</a>')
        self.my_Linkedin.setTextInteractionFlags(Qt.TextBrowserInteraction)
        self.my_Linkedin.setOpenExternalLinks(True)
        self.my_Linkedin.setStyleSheet("font-size: 20px")

        github_url = "https://github.com/NoyBart/assignment5-final/tree/master"
        self.my_github = QLabel(self)
        self.my_github.setGeometry(25,150,350,30)
        self.my_github.setText(f'<a href={github_url}>My GitHub</a>')
        self.my_github.setTextInteractionFlags(Qt.TextBrowserInteraction)
        self.my_github.setOpenExternalLinks(True)
        self.my_github.setStyleSheet("font-size: 20px")

        image = QPixmap('clownme.jpeg').scaled(280,280)

        self.my_picture = QLabel(self)
        self.my_picture.setGeometry(55, 185, 280, 280)
        
        self.my_picture.setPixmap(image)

        
        
if __name__ == '__main__':
    app = QApplication()
    window = AboutWindow()
    window.show()
    app.exec()