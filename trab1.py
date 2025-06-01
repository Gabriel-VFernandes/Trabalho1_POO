import sys

def convert_to_grayscale(ppm_file, pgm_file):
    # Leitura do arquivo PPM
    with open(ppm_file, 'r') as infile:
        lines = [line.strip() for line in infile if not line.startswith('#')]
    
        # Coleta de dados do arquivo .ppm:
        magic_number = lines[0]
        if magic_number != 'P3':
            raise ValueError("Arquivo não está no formato .ppm (P3)!")
        
        largura, altura= map(int, lines[1].split())
        max_value = int(lines[2])
        
        # Leitura dos dados dos pixels do arquivo .ppm
        pixel_data = []
        for line in lines[3:]:
            pixel_data.extend(map(int, line.split()))
        
        # Conversão para tons de cinza
        gray_values = []
        for i in range(0, len(pixel_data), 3):
            red, green, blue = pixel_data[i], pixel_data[i+1], pixel_data[i+2]
            gray = int(round(0.2126 * red + 0.7152 * green + 0.0722 * blue))
            gray = max(0, min(max_value, gray))  #garantir que está no intervalo
            gray_values.append(gray)
           
        # Escrita do arquivo PGM
        with open(pgm_file, 'w') as outfile:
            outfile.write(f"P2\n{largura} {altura}\n{max_value}\n")
            for i in range(0, len(gray_values), largura):
                line = ' '.join(map(str, gray_values[i:i+largura]))
                outfile.write(f"{line}\n")


###########################################################
def convert_to_bin(pgm_file, pbm_file):
    # Leitura do arquivo PGM
    with open(pgm_file, 'r') as infile:
        # Coleta de dados do arquivo .pgm:
        lines = [line.strip() for line in infile if not line.startswith('#')]

        magic_number = lines[0]
        if magic_number != 'P2':
            raise ValueError("Arquivo não está no formato .pgm (P2)!")
                
        largura, altura = map(int, lines[1].split())
        max_value = int(lines[2])
        
        # Leitura dos dados dos pixels do arquivo .pgm 
        matriz_pgm = []
        for line in lines[3:]:
            matriz_pgm.extend(map(int, line.split()))

        # Construção da matriz gray 
        gray = []
        idx_gray = 0
        for i in range(altura):
            new_line = []
            for j in range(largura):
                new_line.append(matriz_pgm[idx_gray])
                idx_gray += 1
            gray.append(new_line)

        # Inicialização da matriz binária
        bin_level = [[0 for j in range(largura)] for i in range(altura)]
        
        # Algoritmo de Floyd-Steinberg (dithering)
        for  i in range(altura): 
            for j in range(largura): 
                old_pixel = gray[i][j] 

                # Limiarização antes do cálculo do erro:
                valor_limiarizado = 1 - min(1, max(0, int(round(gray[i][j] / max_value))))
                bin_level[i][j] = valor_limiarizado

                thr_error = old_pixel - (1 - bin_level[i][j]) * max_value 
                
                # Distribuição dos erros:
                if j < largura - 1:
                    gray[i][j+1] += (7/16) * thr_error
                if i < altura - 1 and j > 0:
                    gray[i+1][j-1] += (3/16) * thr_error
                if i < altura -1: 
                    gray[i+1][j] += (5/16) * thr_error
                if i < altura - 1 and j < largura - 1:    
                    gray[i+1][j+1] += (1/16) * thr_error
                
        # Escrita do Arquivo de saída .pbm
        with open(pbm_file, 'w') as outfile:
            outfile.write(f"P1\n{largura} {altura}\n")
            for i in range(altura):
                line = ' '.join(str(bin_level[i][j]) for j in range(largura))
                outfile.write(line + '\n')


###########################################################
if __name__ == "__main__":
    try:
        original_image_file = sys.argv[1]
        
        base_name = original_image_file.rsplit('.', 1)[0]
        gray_file = f"{base_name}_gray.pgm"
        bin_file = f"{base_name}_bin.pbm"

        convert_to_grayscale(original_image_file, gray_file)
        convert_to_bin(gray_file, bin_file)

        print("Conversão concluída!")

    except Exception as e:
        print(f"Erro: {e}")