from PySide6.QtWidgets import QApplication, QWidget

class Body(QWidget):
    def __init__(self,mass,heat_cap,temp):
        super().__init__()
        if mass <= 0:
            raise ValueError('Mass must be more than 0')
        if heat_cap <= 0:
            raise ValueError('Heat capacity must be more than 0')
        if temp < 0:
            raise ValueError('Temperature must be more than 0')
        
        self.mass = mass
        self.heat_cap = heat_cap
        self.temp = temp


    def add_heat(self, heat):
        delta_t = heat / (self.mass * self.heat_cap)
        self.temp += delta_t
        return self.temp

if __name__ == '__main__':
    app = QApplication()
    window = Body()
    window.show()
    app.exec()