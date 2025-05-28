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
        #coleta de dados da imagem anterior (pgm)
        largura = 
        altura = 

        
        # Conversão para Imagem Binária (PBM) (xyz.ppm -> xyz_bin.pbm)
        #algoritmo de Floyd-Steinberg (dithering)
        #percorre a imagem da cima para baixo, da esquerda para a direita
        bin_level = [[0 for j in range(largura)] for i in range(altura)]

        for  i in range(altura): #percorre linhas
            for j in range(largura): #percorre colunas 
                old_pixel = gray[i][j] # valor atual do pixel

                #limiarização antes do erro
                valor_limiarizado = 1 - min(1, max(0, int(round(gray[i][j] / max_value))))
                
                bin_level[i][j] = valor_limiarizado

                #erro do pixel atual
                thr_error = old_pixel - (1 - bin_level[i][j]) * max_value 
                
                #distribuição dos erros para pixels vizinhos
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
        print(pbm_file, file=outfile)
        num_magico_bin = P1

###########################################################
if __name__ == "__main__":
    # Chamar convert_gray
    # Chamar convert_bin
    # Ver exceções
    # Ver erros