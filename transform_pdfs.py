import base64
import gzip
import os
from io import BytesIO
import json

# 1. COPIE A STRING BASE64 DO CAMPO "pdf" E COLE AQUI:
# Ela começa com "H4sIAAAAAAAAA8z8..." e deve ser colada entre as aspas triplas.
# pdf_base64_string = """
# """


pdf_base64_string = json['data']['docs']['pdf']
categoria = json['data']['categoria']
if json['data']['identificacao_nfse'].get('chave'):
    chave = json['data']['identificacao_nfse']['chave']
else:
    chave = json['data']['identificacao_nfse']['codigo_verificacao']
# Nome do arquivo de saída
nome_arquivo_saida = f"{categoria}{chave}.pdf"

try:
    # 2. Decodifica a string Base64 para dados binários (bytes)
    string_limpa = pdf_base64_string.strip()
    dados_decodificados = base64.b64decode(string_limpa)

    # 3. Tenta descompactar os dados usando Gzip
    # Criamos um objeto BytesIO para tratar os bytes decodificados como um arquivo em memória.
    buffer = BytesIO(dados_decodificados)

    # Abrimos o buffer como um arquivo Gzip para descompactar o conteúdo
    with gzip.GzipFile(fileobj=buffer) as arquivo_gzip:
        # Lê o conteúdo descompactado (que deve ser o PDF binário)
        dados_pdf_descompactados = arquivo_gzip.read()

    # 4. Salva os dados descompactados em um arquivo PDF
    with open(nome_arquivo_saida, "wb") as arquivo_pdf:
        arquivo_pdf.write(dados_pdf_descompactados)

except base64.binascii.Error as e:
    print("❌ Erro de decodificação Base64. Verifique se a string foi copiada corretamente.")
    print(f"Detalhe do erro: {e}")
except Exception as e:
    print(f"❌ Ocorreu um erro ao salvar o arquivo: {e}")
