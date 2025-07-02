import math

class Quaternion:
    def __init__(self, x, y, z, w):
        # Verificação de tipos para todos os componentes
        for val in (x, y, z, w):
            if not isinstance(val, (int, float)):
                raise TypeError("Os componentes devem ser int ou float.")
        self.x = x
        self.y = y
        self.z = z
        self.w = w

    def get_components(self):
        '''Retorna os componentes individuais do quaternion como uma tupla'''
        return (self.x, self.y, self.z, self.w)
    
    def conjugate(self):
        '''Retorna um novo quaternion que é o conjugado, sem alterar o valor do quaternion sobre o qual foi chamado'''
        return Quaternion(self.x, -self.y, -self.z, -self.w)

    def __abs__(self):
        '''Cálculo do valor absoluto (norma)'''
        return math.sqrt(self.x**2 + self.y**2 + self.z**2 + self.w**2)


    #Conversão para cadeias de caracteres
    def __str__(self):
        parts = []
        for val, name in zip([self.x, self.y, self.z, self.w], ['', 'i', 'j', 'k']):
            if val == 0 and name: continue
            if not parts:
                parts.append(f"{val}{name}")
            else:
                parts.append(f"{'+' if val >= 0 else ''}{val}{name}")
        return f"({''.join(parts)})"
    
    #Operadores aritméticos
    def __add__(self):
        

    def __sub__(self):
    

    def __mul__(self):
    

    def __div__(self):

    
    #Operadoress de comparação
    def __eq__(self):


    def __ne__(self):

    
