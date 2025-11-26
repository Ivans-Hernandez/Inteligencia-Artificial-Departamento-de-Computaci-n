import random

class RobotDeReparto:
    def __init__(self):
        self.bateria = 50  # 50 minutos de batería
        self.tiempo_de_entrega = 5  # 5 minutos por entrega
        self.paquetes = {
            'Calle 1': [('Casa 1', 'Alto'), ('Casa 2', 'Medio'), ('Casa 3', 'Bajo')],
            'Calle 2': [('Casa 1', 'Alto'), ('Casa 2', 'Medio'), ('Casa 3', 'Bajo')]
        }
        self.calle_actual = 'Calle 1'
        self.entregas_intento = []
        self.entregas_pendientes = []

    def verificar_bateria(self):
        if self.bateria <= 0:
            print("Batería agotada, regresando a la base.")
            return False
        return True

    def intentar_entrega(self, casa, prioridad):
        # Simular la probabilidad de que el destinatario no esté en casa
        if random.random() <= 0.2:  # 20% de probabilidad
            print(f"{casa} no está en casa, reintentando más tarde.")
            # Guardar el paquete para reintentar más tarde
            self.entregas_pendientes.append((casa, prioridad))
        else:
            print(f"Entrega a {casa} exitosa.")
            self.entregas_intento.append((casa, prioridad))
            self.bateria -= self.tiempo_de_entrega

    def entregar_paquete(self):
        if not self.verificar_bateria():
            return
        for paquete in sorted(self.paquetes[self.calle_actual], key=lambda x: x[1], reverse=True):
            if paquete not in self.entregas_intento and paquete not in self.entregas_pendientes:
                print(f"Intentando entrega a {paquete[0]} con prioridad {paquete[1]}")
                self.intentar_entrega(*paquete)
                if not self.verificar_bateria():
                    return

    def reintentar_entregas(self):
        for paquete in self.entregas_pendientes.copy():
            print(f"Reintentando entrega a {paquete[0]}")
            self.intentar_entrega(*paquete)
            self.entregas_pendientes.remove(paquete)
            if not self.verificar_bateria():
                break

    def cambiar_calle(self):
        if self.calle_actual == 'Calle 1' and 'Calle 2' in self.paquetes:
            self.calle_actual = 'Calle 2'
        else:
            print("Todas las entregas intentadas. Regresando a la base.")
            self.calle_actual = None

    def ejecutar(self):
        while self.calle_actual:
            self.entregar_paquete()
            if not self.entregas_pendientes:
                self.cambiar_calle()
            self.reintentar_entregas()

robot = RobotDeReparto()
robot.ejecutar()
