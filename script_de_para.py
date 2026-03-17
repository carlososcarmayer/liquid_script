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
from constants import CSV_HEADERS, JSONS_FOLDER_PATH


for arquivo in glob.glob(os.path.join(JSONS_FOLDER_PATH, "*.json")):
    # Abrindo e carregando o conteúdo do arquivo
    with open(arquivo, "r", encoding="utf-8") as f:
        data = json.load(f)

        for item in data['accounts']:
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
                writer.writerow(CSV_HEADERS)

                for transaction in transactions:
                    tipo_registro = ''
                    if transaction.get('type') == 'CREDIT':
                        tipo_registro = 'ENTRADA'
                    elif transaction.get('type') == 'DEBIT':
                        tipo_registro = 'SAÍDA'

                    third_party_name, third_party_doc = get_third_party_data(transaction)
                    payment_data = transaction.get('paymentData', {})
                    if payment_data:
                        payment_method = get_refined_payment_method(
                            payment_data.get('paymentMethod', ''))

                    row = [
                        '',
                        transaction.get('description', ''),
                        transaction.get('description', ''),
                        abs(float(transaction.get('amount', ''))),
                        formatar_data_br_simples(transaction.get('date', '')),
                        formatar_data_br_simples(transaction.get('date', '')),
                        payment_method if payment_data else '',
                        tipo_registro,
                        '',
                        '',
                        '',
                        '',
                        third_party_name,
                        third_party_doc,
                    ]
                    writer.writerow(row)
