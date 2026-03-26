import subprocess
from datetime import datetime, timedelta

subprocess.run('cls', shell=True)

try:
    tipo_investimento = input('Escolha o tipo de investimento (CDB ou LCI): ')
    capital = float(input('Digite o valor do capital: '))
    taxa_juros = float(input('Digite a taxa de juros mensal (em %): '))
    meses = int(input('Digite o número de meses: '))
    montante = capital*(1+taxa_juros/100)**meses
    input('\nPressione ENTER para calcular o montante...')
    
    hoje = datetime.now()
    vencimento = hoje + timedelta(days=30*meses)
    
    print('\nResumo do investimento: ')
    print(f'Tipo de investimento: {tipo_investimento}')
    print(f'Capital inicial: R$ {capital:.2f}')
    print(f'Taxa de juros: {taxa_juros:.2f}%')
    print(f'Prazo: {meses} meses')
    print(f'Montante: R${montante:.2f}')
    print('\nData:')
    print('Aplicação:', hoje.strftime('%d/%m/20%y'))
    print(f'Vencimento: {vencimento.strftime('%d/%m/20%y')}')
    input('\nPressione Enter para sair...')
    

except:
    print('Entrada Inválida\nInsira valores numéricos para o capital, taxa dejuros e meses.')
    print('\nPressione Enter para sair...')
    
