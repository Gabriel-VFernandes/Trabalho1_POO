from quaternions import Quaternion
import math

class Cubo:
    def __init__(self):
        #Inicializa os vértices conforme especificado
        self.vertices = [
            (1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1),
        (1, -1, -1), (-1, 1, -1), (-1, -1, 1), (-1, -1, -1)
        ]
        # Verifica se todos os vértices são válidos
        for v in self.vertices:
            if len(v) != 3 or not all(isinstance(coord, (int, float)) for coord in v):
                raise ValueError("Cada vértice deve ser uma tupla de 3 números (int ou float).")


    def rotation(self, axle, degrees): 
        """Aplica rotação usando quaternions."""
        if len(axle) != 3:
            raise ValueError("O eixo deve ser uma sequência de 3 elementos (x, y, z).")
        if not all(isinstance(v, (int, float)) for v in axle):
            raise TypeError("Os componentes do eixo devem ser números (int ou float).")

        angle_rad = math.radians(degrees) 
        
        # Verifica se o eixo é um vetor nulo
        norma = math.sqrt(axle[0]**2 + axle[1]**2 + axle[2]**2)
        if norma == 0:
            raise ValueError("O eixo de rotação não pode ser um vetor nulo!")
        
        #Normaliza o vetor 
        norma = math.sqrt(axle[0] ** 2 + axle[1] ** 2 + axle[2] ** 2)
        vx, vy, vz = (axle[0]/norma), (axle[1]/norma), (axle[2]/norma)

        #Cria a rotação do quaternion
        q_real = math.cos(angle_rad/2)
        q_imag = math.sin(angle_rad/2)
        r = Quaternion(q_real, q_imag * vx, q_imag * vy, q_imag * vz)

        #Rotaciona cada vértice
        new_vertices = []
        for x, y, z in self.vertices:
            p = Quaternion(0, x, y, z)

            #Aplica rotação 
            r_inverse = r.conjugate() / (abs(r) ** 2)
            p_rotaded =  r * p *r_inverse

            #Novas coordenadas
            _, novo_x, novo_y, novo_z = p_rotaded.get_components()
            new_vertices.append((novo_x, novo_y, novo_z))

        self.vertices = new_vertices

    def get_vertices(self):
        """Exibe a lista dos vértices atuais."""
        for i, (x, y, z) in enumerate(self.vertices, 1):
            print(f"Vértice {i}: ({x:.2f}, {y:.2f}, {z:.2f})")

def main():
    cubo = Cubo()
    cubo.get_vertices()

    while True:
        try:
            entry = input("\nForneça um eixo (x, y, z) um ângulo (em graus) ou digite 'sair': ")
            if entry.lower() == 'sair':
                break

            parts = entry.strip().split()
            if len(parts) != 4:
                raise ValueError("Formato inválido!")
            
            x = float(parts[0])
            y = float(parts[1])
            z = float(parts[2])
            angle = float(parts[3])
                
            cubo.rotation((x, y, z), angle)
            print("\nCubo após rotacionar:")
            cubo.get_vertices()
        
        except ValueError as e:
            print(f"Formato inválido: {e}")
        
        except ZeroDivisionError:
            print("Erro: o eixo de rotação não pode ser um vetor nulo")

if __name__ == "__main__":
    main()
