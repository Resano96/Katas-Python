def transferir_dinero(usuario_e, usuario_r, dinero):
    if usuario_e.saldo >= dinero:
        usuario_e.saldo -= dinero
        usuario_r.saldo += dinero
        return f"se ha transferido {dinero} de {usuario_e.nombre} a {usuario_r.nombre}"
    else:
        return f"Saldo insuficiente: {usuario_e.nombre} no puede enviar {dinero} a {usuario_r.nombre}"


class UsuarioBanco:
    def __init__(self, nombre, saldo=0, cuenta_corriente=True):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, dinero):
        if self.saldo >= dinero:
            self.saldo-=dinero
            return f"{dinero} retirado {self.nombre}"
        else:
            return "no se puede realizar"

    def agregar_dinero(self, dinero):
        self.saldo += dinero
        return f"{dinero} añadido a {self.nombre}"

