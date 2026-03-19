# liquid

Ferramenta Python para converter lançamentos financeiros em JSON (em `jsons/`) para CSV de saída.

## O que faz

- Recebe arquivos JSON de transações na pasta `jsons/`.
- Converte cada transação em linha de CSV seguindo layout fixo.
- Gera arquivo CSV por conta/cnpj em formato `cnpj&nome&numero.csv`.

## Estrutura

- `script_de_para.py`: lógica principal de conversão JSON → CSV.
- `helper.py`: funções auxiliares (formatação de data, CNPJ, valores, validações).
- `constants.py`: cabeçalhos e constantes do CSV.
- `jsons/`: recebe arquivos JSON que você joga para processar.

## Como usar

1. Coloque os JSONs em `jsons/`.
2. Execute:

```bash
python script_de_para.py
```

3. Verifique os CSVs de saída no mesmo diretório de execução (ou onde o script salva).

## Observações

- A pasta `jsons/` é apenas para depositar os JSONs de entrada.
- Se quiser, adapte as funções de mapeamento em `script_de_para.py` para seu formato.
- A categoria de `type` (`CREDIT`/`DEBIT`) vira `ENTRADA`/`SAÍDA`.

## Exemplo de fluxo

1. JSON chega em `jsons/`.
2. `script_de_para.py` lê e valida.
3. Construção de `row` com `descricao`, `valor`, `data`, `metodo`, `tipo`, `third_party`.
4. CSV final gerado pronto para importação.

## Suporte

Abra issue para ajustes no mapeamento ou novos casos de JSON.
