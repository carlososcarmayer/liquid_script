import os


# Cabeçalho CSV na ordem exigida
CSV_HEADERS = [
    'PLANO DE CONTAS',
    'DESCRICAO',
    'NOME *',
    'VALOR *',
    'DATA DE VENCIMENTO',
    'DATA DE PAGAMENTO',
    'MÉTODO DE PAGAMENTO',
    'TIPO DE REGISTRO *',
    'STATUS',
    'CENTRO DE CUSTO',
    'COMPETÊNCIA',
    'CONTA',
    'NOME DO TERCEIRO',
    'CPF/CNPJ DO TERCEIRO'
]

# Caminho da pasta de JSONs
JSONS_FOLDER_PATH = os.path.join(os.getcwd(), "jsons")
