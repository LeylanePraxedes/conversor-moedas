import urllib.request
import json

moedas = {
    'real': 'BRL',
    'reais': 'BRL',
    'brl': 'BRL',

    'euro': 'EUR',
    'euros': 'EUR',
    'eur': 'EUR',

    'dolar': 'USD',
    'dólar': 'USD',
    'dolares': 'USD',
    'dólares': 'USD',
    'usd': 'USD',

    'libra': 'GBP',
    'libras': 'GBP',
    'gbp': 'GBP'
}

def pedir_moeda(tipo):
    while True:
        moeda = input(f'Digite a moeda de {tipo}: ').strip().lower()
        if moeda not in moedas:
            print(f'Moeda de {tipo} não reconhecida. Tente novamente.')
        else:
            return moedas[moeda], moeda
        
        
while True:
    codigo_origem, origem = pedir_moeda('origem')
    codigo_destino, destino = pedir_moeda('destino')
    
    while True:
        try:
            valor = float(input('Digite o valor a ser convertido: '))
            break

        except ValueError:
            print('Apenas números são permitidos. Tente novamente.')


    url = f'https://api.exchangerate-api.com/v4/latest/{codigo_origem}'

    try:
        resposta = urllib.request.urlopen(url)
        dados = json.loads(resposta.read())
    except Exception:
        print('Erro ao obter a cotação! Verifique sua internet.')
        continue

    taxa = dados['rates'].get(codigo_destino)

    resultado = valor * taxa

    print(f'Cotação atual: 1 {codigo_origem} = {taxa:.2f} {codigo_destino}')
    print(f'{valor:.2f} {origem} ({codigo_origem}) = {resultado:.2f} {destino} ({codigo_destino})')

    continuar = input('Deseja realizar outra conversão? (s/n) ').strip().lower()

    if continuar != 's':
        print('Encerrando o programa. Obrigado por usar o conversor de moedas!')
        break

