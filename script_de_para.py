import json
import csv
import glob
import os
from helper import (
    formatar_data_br_simples,
    get_refined_payment_method,
    get_third_party_data,
    clean_cnpj_format,
)

# Cabeçalho CSV na ordem exigida
csv_headers = [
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
pasta_jsons = os.path.join(os.getcwd(), "jsons")

for arquivo in glob.glob(os.path.join(pasta_jsons, "*.json")):
    # Abrindo e carregando o conteúdo do arquivo
    with open(arquivo, "r", encoding="utf-8") as f:
        data = json.load(f)

        for i, item in enumerate(data['accounts'], start=1):
            transactions = item.get('transactions', [])
            account_data = item.get('account', {})

            if not transactions:
                continue

            bank_name = account_data['name']
            bank_account_number = account_data['number']
            cnpj = clean_cnpj_format(account_data['taxNumber'])
            csv_file_name = f'{cnpj}&{bank_name}&{bank_account_number}.csv'

            with open(csv_file_name, 'w', newline='', encoding='utf-8') as outfile:
                writer = csv.writer(outfile)
                writer.writerow(csv_headers)

                for transaction in transactions:
                    tipo_registro = ''
                    if transaction.get('type') == 'CREDIT':
                        tipo_registro = 'ENTRADA'
                    elif transaction.get('type') == 'DEBIT':
                        tipo_registro = 'SAÍDA'

                    third_party_name, third_party_doc = get_third_party_data(transaction)
                    row = [
                        '',
                        transaction.get('description', ''),
                        transaction.get('description', ''),
                        abs(float(transaction.get('amount', ''))),
                        formatar_data_br_simples(transaction.get('date', '')),
                        formatar_data_br_simples(transaction.get('date', '')),
                        get_refined_payment_method(
                            transaction.get('paymentData', {}).get('paymentMethod', '')),
                        tipo_registro,
                        '',
                        '',
                        '',
                        '',
                        third_party_name,
                        third_party_doc,
                    ]
                    writer.writerow(row)
