"""Nodos del Árbol de Sintaxis Abstracta (AST) de BootSim DSL.

Un programa se representa como un árbol donde la raíz es un nodo Programa y cada sentencia o expresión es un nodo hijo.
El árbol solo almacena la estructura sintáctica junto con su línea y columna; el parser lo construye y después
se recorre en dos pasadas independientes: primero para validar la semántica (semantica.py) y luego para simular (simulador.py).
"""
from dataclasses import dataclass, field

from reglas_arranque import MAX_PROFUNDIDAD_AST


class ErrorProfundidadAST(Exception):
    """se lanza si el recorrido del AST supera la profundidad maxima permitida."""

    def __init__(self, nodo, limite):
        super().__init__(f'anidamiento excesivo: se superó la profundidad máxima del AST ({limite} niveles)')
        self.nodo = nodo


@dataclass
class Nodo:
    # la posicion va como argumento con nombre para que las subclases puedan tener campos obligatorios
    linea: int = field(default=0, kw_only=True)
    columna: int = field(default=0, kw_only=True)

    mostrar_roles = False

    def hijos(self):
        """lista de pares (rol, [nodos hijos]); un nodo sin hijos devuelve una lista vacia."""
        return []

    def detalle(self):
        """texto corto con los datos propios del nodo (nombre, operador, valor)."""
        return ''


# sentencias

@dataclass
class Programa(Nodo):
    sentencias: list

    def hijos(self):
        return [('sentencias', self.sentencias)]


@dataclass
class Asignar(Nodo):
    nombre: str
    expr: Nodo

    def hijos(self):
        return [('expr', [self.expr])]

    def detalle(self):
        return f'nombre={self.nombre}'


@dataclass
class Comando(Nodo):
    nombre: str
    argumentos: list

    def hijos(self):
        return [('argumentos', self.argumentos)]

    def detalle(self):
        return self.nombre


@dataclass
class Si(Nodo):
    condicion: Nodo
    entonces: list
    sino: list

    mostrar_roles = True

    def hijos(self):
        return [('condicion', [self.condicion]), ('entonces', self.entonces), ('sino', self.sino)]


@dataclass
class Repetir(Nodo):
    cantidad: Nodo
    cuerpo: list

    mostrar_roles = True

    def hijos(self):
        return [('cantidad', [self.cantidad]), ('cuerpo', self.cuerpo)]


@dataclass
class Bloque(Nodo):
    sentencias: list

    def hijos(self):
        return [('sentencias', self.sentencias)]


@dataclass
class Invalida(Nodo):
    # marca el lugar de una sentencia con error que el parser salto para poder seguir leyendo
    pass


# expresiones 

@dataclass
class BinOp(Nodo):
    operador: str
    izq: Nodo
    der: Nodo

    def hijos(self):
        return [('izq', [self.izq]), ('der', [self.der])]

    def detalle(self):
        return self.operador


@dataclass
class UnOp(Nodo):
    operador: str
    operando: Nodo

    def hijos(self):
        return [('operando', [self.operando])]

    def detalle(self):
        return self.operador


@dataclass
class Literal(Nodo):
    valor: object
    tipo: str

    def detalle(self):
        if self.tipo == 'booleano':
            return 'booleano ' + ('TRUE' if self.valor else 'FALSE')
        return f'{self.tipo} {self.valor!r}'


@dataclass
class Variable(Nodo):
    nombre: str

    def detalle(self):
        return self.nombre


@dataclass
class Opcion(Nodo):
    valor: str

    def detalle(self):
        return self.valor


# recorrido y dibujo

def recorrer(nodo):
    """entrega el nodo y todos sus descendientes, de arriba hacia abajo y de izquierda a derecha (iterativo)."""
    pila = [nodo]
    while pila:
        actual = pila.pop()
        yield actual
        hijos = [hijo for _, lista in actual.hijos() for hijo in lista]
        for hijo in reversed(hijos):
            pila.append(hijo)


class Visitante:
    """base para las dos pasadas sobre el arbol (semantica y simulacion).

    visitar(nodo) llama al metodo visitar_<NombreDelNodo> si existe; si no, visita los hijos.
    """

    max_profundidad = MAX_PROFUNDIDAD_AST

    def visitar(self, nodo):
        profundidad = getattr(self, '_profundidad', 0) + 1
        if profundidad > self.max_profundidad:
            raise ErrorProfundidadAST(nodo, self.max_profundidad)
        self._profundidad = profundidad
        try:
            metodo = getattr(self, 'visitar_' + type(nodo).__name__, self.visitar_generico)
            return metodo(nodo)
        finally:
            self._profundidad = profundidad - 1

    def visitar_generico(self, nodo):
        for _, lista in nodo.hijos():
            for hijo in lista:
                self.visitar(hijo)


def formatear_arbol(raiz, posiciones=True):
    """texto indentado del arbol, para la opcion --debug. cada nivel baja dos espacios (iterativo)."""
    lineas = []
    # cada entrada en la pila es ('nodo', nodo, nivel) o ('rol', nombre_rol, nivel)
    pila = [('nodo', raiz, 0)]
    while pila:
        clase, objeto, nivel = pila.pop()
        if clase == 'rol':
            lineas.append('  ' * nivel + f'{objeto}:')
            continue
        etiqueta = type(objeto).__name__
        detalle = objeto.detalle()
        texto = '  ' * nivel + etiqueta + (f' {detalle}' if detalle else '')
        if posiciones:
            texto += f'  [{objeto.linea}:{objeto.columna}]'
        lineas.append(texto)
        pendientes = []
        for rol, hijos in objeto.hijos():
            if objeto.mostrar_roles:
                if not hijos:
                    continue
                pendientes.append(('rol', rol, nivel + 1))
                for hijo in hijos:
                    pendientes.append(('nodo', hijo, nivel + 2))
            else:
                for hijo in hijos:
                    pendientes.append(('nodo', hijo, nivel + 1))
        for item in reversed(pendientes):
            pila.append(item)
    return '\n'.join(lineas)
