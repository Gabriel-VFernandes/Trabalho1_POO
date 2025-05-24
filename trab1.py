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

    # Conversão para Imagem Binária (PBM) (xyz.ppm -> xyz_bin.pgm)
    #algoritmo de Floyd-Steinberg 

    # Gerar o nome de saída no formato xyz_bin.pbm

    # Escrita do Arquivo de saída PBM

###########################################################
if __name__ == "__main__":
    # Chamar convert_gray
    # Chamar convert_bin
    # Ver exceções
    # Ver erros