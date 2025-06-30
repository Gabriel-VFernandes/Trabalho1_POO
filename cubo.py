from quaternions import Quaternion 
import math

class Cubo:
    def __init__(self):
        #Inicializa os vértices conforme especificado
        self.vertices = [
            (1, 1, 1), (1, 1, -1), (1, -1, 1), (-1, 1, 1),
        (1, -1, -1), (-1, 1, -1), (-1, -1, 1), (-1, -1, -1)
        ]


    def rotation(self, axle, degrees): #Aplica rotação usando quaternions
        angle_rad = math.radians(degrees) 
        
        #Normaliza o vetor 
        norma = math.sqrt(axle[0] ** 2, axle[1] ** 2, axle[2] ** 2)
        vx, vy, vz = (axle[0]/norma), (axle[1]/norma), (axle[2]/norma)

        #Criar a rotação do quaternion
        q_real = math.cos(angle_rad/2)
        q_imag = math.sin(angle_rad/2)
        r = Quaternion(q_real, q_imag * vx, q_imag * vy, q_imag * vz)

        #Rotacionar cada vértice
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
        #Retorna lista dos vértices atuais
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
            parts = entry.lower()

            if len(entry) != 4:
                raise ValueError("Formato inválido")
            
            x = float(parts[0])
            y = float(parts[1])
            z = float(parts[2])
            angle = float(parts[3])
                
            cubo.rotacionar((x, y, z), angle)
            print("\nCubo após rotacionar")
            cubo.get_vertices()
        
        except ValueError as e:
            print("Formato inválido {e}")
        
        except ZeroDivisionError:
            print("Erro: o eixo de rotação não pode ser um vetor nulo")


    if __name__ == "__main__":
        try:
            pass

        except:
            pass
