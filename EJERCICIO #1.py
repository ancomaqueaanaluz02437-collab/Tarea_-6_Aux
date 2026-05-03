class Mueble:
    def __init__(self, t, m):
        self.tipo = t
        self.material = m

class Habitacion:
    def __init__(self, nom, tam):
        self.nombre = nom
        self.tam = tam
        self.cant = 0
        self.lista = []
    def agregarMueble(self, x):
        if self.cant < 100:
            self.lista.append(x)
            self.cant = self.cant + 1

class Departamento:
    def __init__(self, puerta, piso):
        self.puerta = puerta
        self.piso = piso
        self.cantH = 0
        self.habs = []
    def agregarHabitacion(self, h):
        if self.cantH < 100:
            self.habs.append(h)
            self.cantH = self.cantH + 1
    def totalMuebles(self):
        s = 0
        for x in self.habs:
            s = s + x.cant
        return s

class Parqueo:
    def __init__(self, cap, precio):
        self.cap = cap
        self.precio = precio
        self.cant = 0
        self.autos = []
    def agregarAuto(self, pl):
        if self.cant < self.cap:
            self.autos.append(pl)
            self.cant = self.cant + 1
            print("Auto:", pl)
        else:
            print("Sin espacio")

class Edificio:
    def __init__(self, nom, sup):
        self.nombre = nom
        self.superficie = sup
        self.cantD = 0
        self.deps = []
        self.parq = None
    def agregarDepartamento(self, d):
        if self.cantD < 100:
            self.deps.append(d)
            self.cantD = self.cantD + 1
    def agregarParqueo(self, p):
        self.parq = p
    def mayorHab(self, piso):
        m = -1
        dep = None
        for d in self.deps:
            if d.piso == piso:
                if d.cantH > m:
                    m = d.cantH
                    dep = d
        if dep != None:
            print("Depto:", dep.puerta, "->", m)
    def ponerMueble(self, puerta, piso, nomHab, m):
        for d in self.deps:
            if d.puerta == puerta and d.piso == piso:
                for h in d.habs:
                    if h.nombre == nomHab:
                        h.agregarMueble(m)
                        print("Agregado en", nomHab)
    def mayorMuebles(self):
        m = -1
        for d in self.deps:
            if d.totalMuebles() > m:
                m = d.totalMuebles()

        for d in self.deps:
            if d.totalMuebles() == m:
                print("Depto:", d.puerta, "Total:", m)
    def habMayor(self, piso):
        m = -1
        nom = ""
        for d in self.deps:
            if d.piso == piso:
                for h in d.habs:
                    if h.cant > m:
                        m = h.cant
                        nom = h.nombre
        print("Habitacion:", nom)
    def eliminar(self):
        aux = []
        for d in self.deps:
            if esPrimo(d.cantH):
                print("Se elimina:", d.puerta)
            else:
                aux.append(d)
        self.deps = aux

def esPrimo(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

e = Edificio("Torres", 500)
p = Parqueo(2, 10)
e.agregarParqueo(p)
d1 = Departamento(101, 1)
d2 = Departamento(102, 1)
h1 = Habitacion("Sala", 20)
h2 = Habitacion("Dorm", 15)
h3 = Habitacion("Cocina", 10)
d1.agregarHabitacion(h1)
d1.agregarHabitacion(h2)
d2.agregarHabitacion(h3)
e.agregarDepartamento(d1)
e.agregarDepartamento(d2)
h1.agregarMueble(Mueble("Mesa", "Madera"))
h1.agregarMueble(Mueble("Silla", "Plastico"))
print("\nMas habitaciones:")
e.mayorHab(1)
print("\nAgregar mueble:")
e.ponerMueble(101, 1, "Sala", Mueble("Cama", "Metal"))
print("\nDepto con mas muebles:")
e.mayorMuebles()
print("\nHabitacion con mas muebles:")
e.habMayor(1)
print("\nEliminar primos:")
e.eliminar()
print("\nParqueo:")
p.agregarAuto("123")
p.agregarAuto("456")
p.agregarAuto("789")











































