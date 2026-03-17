from datetime import datetime

def formatar_data_br_simples(data_iso):
    """
    Transforma uma string de data 'YYYY-MM-DDTHH:MM:SS.sssZ' para 'dd/mm/aaaa'.
    (Versão simplificada sem tratamento robusto de erros.)
    """
    # 1. Remove o 'Z' para compatibilidade com fromisoformat em algumas versões
    data_iso_limpa = data_iso.removesuffix('Z')

    # 2. Converte a string ISO 8601 para objeto datetime
    objeto_datetime = datetime.fromisoformat(data_iso_limpa)

    # 3. Formata para o padrão brasileiro 'dd/mm/aaaa'
    return objeto_datetime.strftime('%d/%m/%Y')


def get_refined_payment_method(payment_method):
    if payment_method == 'OTHER':
        return 'OUTRO'

    else:
        return payment_method


def get_third_party_data(transaction):
    # Determina a terceira parte (Payer ou Receiver)
    third_party_name = ''
    third_party_doc = ''
    if transaction['type'] == 'CREDIT':
        # Se é CRÉDITO (entrada), o dinheiro veio do PAYER (pagador) ou o RECEIVER sou eu.
        # O terceiro é o pagador (PAYER)
        third_party_name, third_party_doc = extract_third_party_info(transaction, 'payer')
        if not third_party_name and not third_party_doc:
            # Fallback: se o payer não tem info, tenta o receiver (se a conta for PJ e o receiver
            # for o cliente, pode ser)
            # No contexto de boleto (CREDIT/BOLETO no snippet), o receiver é o beneficiário do
            # boleto (eu), então o pagador é o terceiro
            # Mas se a transação for uma transferência para minha conta, o "payer" é quem pagou.
            # Para simplificar, vou usar o 'description' como fallback.
            pass

    elif transaction['type'] == 'DEBIT':
        # Se é DÉBITO (saída), o dinheiro foi para o RECEIVER (beneficiário)
        # O terceiro é o beneficiário (RECEIVER)
        third_party_name, third_party_doc = extract_third_party_info(transaction, 'receiver')
        if not third_party_name and not third_party_doc:
            # Fallback: tenta o payer (que neste caso seria a minha conta). Não faz sentido.
            pass
    return third_party_name, third_party_doc


def extract_third_party_info(transaction, role):
    """Extrai o nome e CPF/CNPJ da parte (payer ou receiver) para uma transação."""
    payment_data = transaction.get('paymentData', {})
    if payment_data:
        party = payment_data.get(role, {})
        name = party.get('name', '')
        document = party.get('documentNumber', {})
        if document:
            document = document.get('value', '')
        return name, document
    else:
        return '', ''

def clean_cnpj_format(cnpj: str) -> str:
    """
    Remove pontos, barras e traços de um CNPJ formatado.
    Exemplo: '42.378.120/0001-77' → '42378120000177'
    """
    return ''.join(filter(str.isdigit, cnpj))
