import math

class Matriz:
    def __init__(self, filas, columnas):
        if not self._entero_valido_no_bool(filas) or not self._entero_valido_no_bool(columnas):
            raise TypeError("El numero de filas o columnas no es un entero")

        if filas <= 0 or columnas <= 0:
            raise ValueError("Las filas y columnas deben ser un entero positivo")

        self.filas = filas
        self.columnas = columnas
        self.matriz = [[1 for _ in range(columnas)] for _ in range(filas)]

    @staticmethod
    def _entero_valido_no_bool(valor):
        return isinstance(valor, int) and not isinstance(valor, bool)

    @staticmethod
    def _validar_valor_numerico(valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("Valor no numérico")
        if math.isnan(valor):
            raise ValueError("El valor resultante es NaN (no definido)")
        if not math.isfinite(valor):
            raise OverflowError("Desbordamiento numérico (infinito)")
        
    def set_elemento(self, indices, valor):
            fila, columna = self._validar_indices(indices)
            self._validar_valor_numerico(valor)
            self.matriz[fila - 1][columna - 1] = valor
        
    def _validar_indices(self, indices):
        if not isinstance(indices, tuple) or len(indices) != 2:
            raise TypeError("Se esperaban dos índices (fila, columna)")
        
        fila, columna = indices
        if not self._entero_valido_no_bool(fila) or not self._entero_valido_no_bool(columna):
            raise TypeError("Los índices deben ser enteros")
        
        if not (1 <= fila <= self.filas) or not (1 <= columna <= self.columnas):
            raise ValueError("Índice fuera de rango")
        
        return fila, columna


    def _operacion_elemento_a_elemento(self, other, operacion):
        
        if not isinstance(other, Matriz):
            raise TypeError(f"Se esperaba un objeto de tipo Matriz, pero se recibió {type(other)}")

        if self.filas != other.filas or self.columnas != other.columnas:
            raise ValueError("El orden de las matrices no coincide")
        

        resultado = Matriz(self.filas, self.columnas)
        for i in range(self.filas):
            for j in range(self.columnas):
                valor = operacion(self.matriz[i][j], other.matriz[i][j])
                self._validar_valor_numerico(valor)
                resultado.matriz[i][j] = valor
        return resultado
    
    def _matriz_por_escalar(self, escalar):
        self._validar_valor_numerico(escalar)
        resultado = Matriz(self.filas, self.columnas)
        for i in range(self.filas):
            for j in range(self.columnas):
                valor = escalar * self.matriz[i][j]
                self._validar_valor_numerico(valor)
                resultado.matriz[i][j] = valor
        return resultado
    
    def _multiplicacion_de_matrices(self, other):
        
        resultado = Matriz(self.filas, other.columnas)
        
        for i in range(resultado.filas):
            for j in range(resultado.columnas):
                valor = 0
                for k in range(self.columnas):
                    valor += self.matriz[i][k] * other.matriz[k][j]
                self._validar_valor_numerico(valor)
                resultado.matriz[i][j] = valor
                
        return resultado    
    
    def transponer(self):
        
        resultado = Matriz(self.columnas, self.filas)
        for i in range(resultado.filas):
            for j in range(resultado.columnas):
                resultado.matriz[i][j] = self.matriz[j][i]
        return resultado
    
    def intercambiar_filas(self, fila1, fila2):
        
        self._validar_filas(fila1, fila2)
            
        fila = self.matriz[fila1-1]
        self.matriz[fila1-1] = self.matriz[fila2-1]
        self.matriz[fila2-1] = fila
        
    def multiplicar_fila_por_escalar(self, fila, escalar):
        
        self._validar_filas(fila)
        self._validar_valor_numerico(escalar)
        if escalar == 0:
            raise ValueError("No se puede multiplicar la fila por 0")
        
        for i in range(self.columnas):
            
            valor = self.matriz[fila-1][i] * escalar
            self._validar_valor_numerico(valor)
            self.matriz[fila-1][i] = valor
    
    def sumar_multiplo_de_fila(self, fila1, fila2, escalar):
        
        self._validar_filas(fila1, fila2)
        
        if fila1 == fila2:
            raise ValueError("Las filas no pueden ser iguales")
        
        self._validar_valor_numerico(escalar)
        
        if escalar == 0:
            raise ValueError("No se puede multiplicar la fila por 0")
        
        
        for i in range(self.columnas):
            valor =  self.matriz[fila1-1][i] + (escalar * self.matriz[fila2-1][i])
            self._validar_valor_numerico(valor)
            self.matriz[fila1-1][i] = valor
        
    def _validar_filas(self, *filas):
        
        for fila in filas:
            
            if not self._entero_valido_no_bool(fila):
                raise ValueError("Las filas deben ser enteros positivos")
            if not(1 <=fila <= self.filas):
                raise ValueError("Fila fuera de rango")        
        
    @classmethod
    def lista_a_matriz(cls, lista):
        if not isinstance(lista, list):
            raise TypeError("Se esperaba una lista bidimensional")
        if len(lista) == 0:
            raise ValueError("La lista no puede estar vacía")
        if not isinstance(lista[0], list):
            raise TypeError("Se esperaba una lista bidimensional")
        if len(lista[0]) == 0:
            raise ValueError("Las filas no pueden estar vacías")

        filas = len(lista)
        columnas = len(lista[0])
        resultado = [[0 for _ in range(columnas)] for _ in range(filas)]

        for i, fila in enumerate(lista):
            if not isinstance(fila, list):
                raise TypeError("Se esperaba una lista bidimensional")
            if len(fila) != columnas:
                raise ValueError("Todas las filas deben tener el mismo número de columnas")
            for j, elemento in enumerate(fila):
                cls._validar_valor_numerico(elemento)
                resultado[i][j] = elemento

        instancia = cls(filas, columnas)
        instancia.matriz = resultado
        return instancia
    
    def __str__(self):
            return "\n".join([" ".join(map(str, fila)) for fila in self.matriz]) + "\n"

    def __add__(self, other):
        return self._operacion_elemento_a_elemento(other, lambda a, b: a + b)

    def __sub__(self, other):
        return self._operacion_elemento_a_elemento(other, lambda a, b: a - b)

    def __mul__(self, other):
        
        if isinstance(other, (int, float)) and not isinstance(other, bool):
            return self._matriz_por_escalar(other)
        
        if isinstance(other, Matriz):
            if self.columnas != other.filas:
                raise ValueError("No se pueden multiplicar las matrices: el número de columnas de la matriz izquierda debe coincidir con el número de filas de la matriz derecha")
            return self._multiplicacion_de_matrices(other)

        raise TypeError(f"Operación no soportada entre Matriz y {type(other)}")

    def __rmul__(self, other):
        return self.__mul__(other)
    
    def __getitem__(self, indices):
       
        fila, columna = self._validar_indices(indices)
        return self.matriz[fila - 1][columna - 1]
    
    def __setitem__(self, indices, valor):
        
        self.set_elemento(indices, valor)  
        
    def __eq__(self, other):
        if not isinstance(other, Matriz) :
            return NotImplemented

        if self.filas != other.filas or self.columnas != other.columnas:
            return False
        
        for i in range(self.filas):
            for j in range(self.columnas):
                if self.matriz[i][j] != other.matriz[i][j]:
                    return False
        return True

clist =  [[1,-1,2],
          [3,2,4],
          [0,1,-2]]

cinvlist = [[1,0,1],
            [-(3/4), 1/4,-(1/4)],
            [-(3/8),1/8,-(5/8)]]

c = Matriz.lista_a_matriz(clist)
c1 = Matriz.lista_a_matriz(cinvlist)


print(c)
print(c1)

mul = c1*c 

print(mul)


