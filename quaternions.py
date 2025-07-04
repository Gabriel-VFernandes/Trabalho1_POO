import math

class Quaternion:
    def __init__(self, x, y, z, w):
        for valor in (x, y, z, w):
            if not isinstance(valor, (int, float)):
                raise TypeError("Os componentes devem ser int ou float!")
        self._x = x
        self._y = y
        self._z = z
        self._w = w

    @classmethod
    def from_number(cls, valor):
        """Cria um quaternion a partir de um número int, float ou complexo."""
        if isinstance(valor, (int, float)):
            return cls(valor, 0, 0, 0)
        elif isinstance(valor, complex):
            return cls(valor.real, valor.imag, 0, 0)
        else:
            raise TypeError("O argumento deve ser int, float ou complexo!")

    @classmethod
    def from_components(cls, *args):
        """Cria um quaternion a partir de até 4 componentes, preenchendo com zeros se faltar."""
        if len(args) > 4:
            raise TypeError("Máximo de 4 argumentos permitidos!")
        val_completo = list(args) + [0] * (4 - len(args))
        for componente in val_completo:
            if not isinstance(componente, (int, float)):
                raise TypeError("Componentes devem ser int ou float!")
        return cls(*val_completo)

    def get_components(self):
        """Retorna os componentes individuais do quaternion como uma tupla."""
        return (self._x, self._y, self._z, self._w)
    
    def conjugate(self):
        """Retorna um novo quaternion que é o conjugado, sem alterar o original."""
        return Quaternion(self._x, -self._y, -self._z, -self._w)

    def __abs__(self):
        """Cálculo do valor absoluto (norma)."""
        return math.sqrt(self._x**2 + self._y**2 + self._z**2 + self._w**2)

    def __str__(self):
        """Representação em string no formato (x + yi + zj + wk)."""
        parts = []
        for val, name in zip([self._x, self._y, self._z, self._w], ['', 'i', 'j', 'k']):
            if val == 0 and name:
                continue
            if not parts:
                parts.append(f"{val}{name}")
            else:
                parts.append(f"{'+' if val >= 0 else ''}{val}{name}")
        return f"({''.join(parts)})"

    def __add__(self, other):
        if isinstance(other, Quaternion):
            return Quaternion(self._x + other._x, self._y + other._y, self._z + other._z, self._w + other._w)
        elif isinstance(other, (int, float)):
            return Quaternion(self._x + other, self._y, self._z, self._w)
        elif isinstance(other, complex):
            return Quaternion(self._x + other.real, self._y + other.imag, self._z, self._w)
        else:
            return NotImplemented

    def __radd__(self, other):
        return self.__add__(other)
    
    def __sub__(self, other):
        if isinstance(other, Quaternion):
            return Quaternion(self._x - other._x, self._y - other._y, self._z - other._z, self._w - other._w)
        elif isinstance(other, (int, float)):
            return Quaternion(self._x - other, self._y, self._z, self._w)
        elif isinstance(other, complex):
            return Quaternion(self._x - other.real, self._y - other.imag, self._z, self._w)
        else:
            return NotImplemented
        
    def __rsub__(self, other):
        if isinstance(other, (int, float)):
            return Quaternion(other, 0, 0, 0).__sub__(self)
        elif isinstance(other, complex):
            return Quaternion(other.real, other.imag, 0, 0).__sub__(self)
        else:
            return NotImplemented

    def __mul__(self, other):
        if isinstance(other, Quaternion):
            a1, b1, c1, d1 = self._x, self._y, self._z, self._w
            a2, b2, c2, d2 = other._x, other._y, other._z, other._w
            return Quaternion(
                a1*a2 - b1*b2 - c1*c2 - d1*d2,
                a1*b2 + b1*a2 + c1*d2 - d1*c2,
                a1*c2 - b1*d2 + c1*a2 + d1*b2,
                a1*d2 + b1*c2 - c1*b2 + d1*a2
            )
        elif isinstance(other, (int, float)):
            return Quaternion(self._x * other, self._y * other, self._z * other, self._w * other)
        elif isinstance(other, complex):
            return self * Quaternion(other.real, other.imag, 0, 0)
        else:
            return NotImplemented    
    
    def __rmul__(self, other):
        return self.__mul__(other)

    def inverse(self):
        """Retorna o inverso do quaternion."""
        norm_sq = self._x**2 + self._y**2 + self._z**2 + self._w**2
        if norm_sq == 0:
            raise ZeroDivisionError("Não existe inverso para o quaternion nulo!")
        conj = self.conjugate()
        return Quaternion(conj._x / norm_sq, conj._y / norm_sq, conj._z / norm_sq, conj._w / norm_sq)

    def __truediv__(self, other):
        if isinstance(other, Quaternion):
            return self * other.inverse()
        elif isinstance(other, (int, float)):
            if other == 0:
                raise ZeroDivisionError("Divisão por zero!")
            return Quaternion(self._x / other, self._y / other, self._z / other, self._w / other)
        elif isinstance(other, complex):
            return self / Quaternion(other.real, other.imag, 0, 0)
        else:
            return NotImplemented
    
    def __rtruediv__(self, other):
        if isinstance(other, (int, float)):
            return Quaternion(other, 0, 0, 0).__truediv__(self)
        elif isinstance(other, complex):
            return Quaternion(other.real, other.imag, 0, 0).__truediv__(self)
        else:
            return NotImplemented
    
    def __eq__(self, other):
        if isinstance(other, Quaternion):
            return (self._x, self._y, self._z, self._w) == (other._x, other._y, other._z, other._w)
        elif isinstance(other, (int, float)):
            return (self._x, self._y, self._z, self._w) == (other, 0, 0, 0)
        elif isinstance(other, complex):
            return (self._x, self._y, self._z, self._w) == (other.real, other.imag, 0, 0)
        else:
            return False

    def __ne__(self, other):
        return not self.__eq__(other)