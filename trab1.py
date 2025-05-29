import sys
import math
import copy

# Receber o nome do arquivo de entrada (enunciado)
original_image_file = sys.argv[1]

def convert_gray(ppm_file, pgm_file): 
    # Leitura do arquivo PPM 

        
    # Conversão para níveis de Cinza (xyz.ppm -> xyz_gray.pgm)


    # Escrita do Arquivo de saída PGM


###########################################################
def convert_bin(pgm_file, pbm_file): 
    # Ler a imagem em tons de cinza (PGM)
    with open(pgm_file, 'r') as infile, open(pbm_file, 'w') as outfile:
        # Coleta de dados do arquivo .pgm
        num_magico = infile.readline().strip()
        if num_magico != 'P2':
            raise ValueError("Arquivo não está no formato .pgm!")
        
        line = infile.readline().strip()
        while line.startswith('#'): # para ignorar comentários:
            line = infile.readline().strip()
        
        largura, altura = map(int, line.split())
        max_value = int(infile.readline().strip())
        
        # Montar a matriz gray (imagem em tons de cinza)


        
        bin_level = [[0 for j in range(largura)] for i in range(altura)]
        
        # Algoritmo de Floyd-Steinberg (dithering):
        for  i in range(altura): 
            for j in range(largura): 
                old_pixel = gray[i][j] 

                # Limiarização antes do cálculo do erro:
                valor_limiarizado = 1 - min(1, max(0, int(round(gray[i][j] / max_value))))
                bin_level[i][j] = valor_limiarizado

                # Erro do pixel atual:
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
                
        # Gerar o nome de saída no formato xyz_bin.pbm

        # Escrita do Arquivo de saída PBM



###########################################################
if __name__ == "__main__":
    # Chamar convert_gray
    # Chamar convert_bin
    # Ver exceções
    # Ver erros