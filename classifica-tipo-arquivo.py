# acript de classificação de arquivos
import os

# Diretório da pasta contendo os arquivos XML
directory = r'D:\DESCOMPACTADOS'

# Listas para armazenar os tipos de arquivos e a quantidade de cada tipo
types_of_files = {}
files_count = {}

# Array com as descrições dos tipos de arquivos
file_descriptions = {
    'procNFe': 'Nota Fiscal Outras OPERAÇÕES',
    'inutNFe': 'Inscrição Notarial',
    'procEventoNfe': 'Eventos NFE',
    'CT_e': 'DOCUMENTO DE TRANSPORTE - Nota Fiscal Eletrônica',
    '-nfe': 'Vendas'
}

# Percorre todos os arquivos no diretório
for filename in os.listdir(directory):
    if filename.endswith('.xml'):
        # Constrói o caminho completo do arquivo XML
        file_path = os.path.join(directory, filename)
        
        # Classifica o tipo de arquivo com base na descrição fornecida
        for procNFe, description in file_descriptions.items():
            if procNFe.lower() in filename.lower():
                file_type = description
        
        # Adiciona o arquivo à lista se ele não estiver presente
        if file_type not in types_of_files:
            types_of_files[file_type] = 0
        
        # Incrementa a quantidade de arquivos do tipo especificado
        types_of_files[file_type] += 1
        
        # Conta o total de arquivos
        if filename not in files_count:
            files_count[filename] = 0
        
        files_count[filename] += 1

# Exibe as quantidades de cada tipo de arquivo
for file_type, count in types_of_files.items():
    print(f"Tipo: {file_type}, Qtde: {count}")

# Exibe o total de arquivos
print("\nTotal de Arquivos:", sum(files_count.values()))

