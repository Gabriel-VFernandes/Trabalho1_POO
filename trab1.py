import sys
import math
import copy

def convert_gray(ppm_file, pgm_file): 
    # Leitura do arquivo PPM 

        
    # Conversão para níveis de Cinza (xyz.ppm -> xyz_gray.pgm)


    # Escrita do Arquivo de saída PGM


###########################################################
def convert_bin(pgm_file, pbm_file): 
    # Abrir o arquivo .pgm para leitura e o .pbm para escrita:
    with open(pgm_file, 'r') as infile, open(pbm_file, 'w') as outfile:
        # Coleta de dados do arquivo .pgm:
        num_magico = infile.readline().strip()
        if num_magico != 'P2':
            raise ValueError("Arquivo não está no formato .pgm (P2)!")
        
        line = infile.readline().strip()
        while line.startswith('#'): # para ignorar comentários:
            line = infile.readline().strip()
        
        largura, altura = map(int, line.split())
        max_value = int(infile.readline().strip())
        
        # Ler todos os valores de pixels do arquivo .pgm 
        matriz_pgm = []
        for linha_pgm in infile:
                for valor in linha_pgm.strip().split():
                    matriz_pgm.append(int(valor))

        # Montar a matriz gray (imagem em tons de cinza)
        gray = []
        idx_gray = 0
        for i in range(altura):
            linha_nova = []
            for j in range(largura):
                linha_nova.append(matriz_pgm[idx_gray])
                idx_gray += 1
            gray.append(linha_nova)


        # Inicializar matriz binária (criação matriz nula)
        bin_level = [[0 for j in range(largura)] for i in range(altura)]
        
        # Algoritmo de Floyd-Steinberg (dithering):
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
        outfile.write("P1\n")
        outfile.write(f"{largura} {altura}\n")
        for i in range(altura):
            linha_pbm = ' '.join(str(bin_level[i][j]) for j in range(largura))
            outfile.write(linha_pbm + '\n')


###########################################################
if __name__ == "__main__":
    try:
        # Receber o nome do arquivo de entrada:
        original_image_file = sys.argv[1]
        
        # Gerando nome dos arquivos de saída:
        base_name = original_image_file.rsplit('.', 1)
        gray_file = f"{base_name[0]}_gray.pgm"
        bin_file = f"{base_name[0]}_bin.pbm"

        # Chamada das conversões:
        convert_gray(original_image_file, gray_file)
        convert_bin(gray_file, bin_file)

        print("Conversão concluída!")

    except Exception as e:
        print(f"Erro: {e}")