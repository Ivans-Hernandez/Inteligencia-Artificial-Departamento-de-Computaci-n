REGLAS = {'sin-boleto': 'pedir-boleto',
          'con-boleto': 'verificar-boleto',
          'boleto-valido': 'ingresar-anden',
          'boleto-invalido': 'pedir-nuevo-boleto'}

MODELO = {('sin-boleto', 'pedir-boleto', 'boleto'): 'con-boleto',
          ('con-boleto', 'verificar-boleto', 'valido'): 'boleto-valido',
          ('con-boleto', 'verificar-boleto', 'invalido'): 'boleto-invalido',
          ('boleto-valido', 'ingresar-anden', 'ingresado'): 'sin-boleto',
          ('boleto-invalido', 'pedir-nuevo-boleto', 'nuevo-boleto'): 'con-boleto'}

class ModeloBoletoMetro:
    def _init_(self, modelo, reglas, estado_inicial='', accion_inicial=''):
        self.modelo = modelo
        self.reglas = reglas
        self.estado_inicial = estado_inicial
        self.accion_inicial = accion_inicial
        self.accion = None
        self.estado = self.estado_inicial
        self.u_accion = self.accion_inicial

    def actuar(self, percepcion):
        if not percepcion:
            return self.accion_inicial
        clave = (self.estado, self.u_accion, percepcion)
        if clave not in self.modelo.keys():
            self.estado = self.estado_inicial
            self.accion = self.accion_inicial
            self.u_accion = self.accion_inicial
            return self.accion_inicial
        self.estado = self.modelo[clave]
        if self.estado not in self.reglas.keys():
            self.estado = self.estado_inicial
            self.accion = self.accion_inicial
            self.u_accion = self.accion_inicial
            return self.accion_inicial
        accion = self.reglas[self.estado]
        self.u_accion = accion
        return accion

exp = ModeloBoletoMetro(MODELO, REGLAS, 'sin-boleto', 'pedir-boleto')
percepcion = input("Indicar percepción (por ejemplo, 'boleto' o 'invalido'): ")
while percepcion:
    accion = exp.actuar(percepcion)
    print(accion)
    percepcion = input("Indicar percepción: ")