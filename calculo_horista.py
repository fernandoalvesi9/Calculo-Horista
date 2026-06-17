# CALCULO DE HORISTA projeto
# FERNANDO ALVES
#=====================================
import os

def limpar_console():
    os.system('cls' if os.name == 'nt' else 'clear')

# DEFINIÇÃO DE CORES
VERMELHO = '\033[91m'
VERDE    = '\033[92m'
AZUL     = '\033[94m'
NEGRITO  = '\033[1m'
RESET    = '\033[0m'

print (AZUL + NEGRITO + "===========================================================")
print ("=======  SISTEMA DE PAGAMENTO: TRABALHADOR HORISTA  =======")
print ("===========================================================")

# ENTRADA: IDENTIFICAÇÃO DO TRABALHADOR

print ("===========================================================")
print ("============= IDENTIFICAÇÃO DO TRABALHADOR ================")
print ("===========================================================" + RESET)

NOME = ""
while NOME == "" or NOME.replace(" ", "").isalpha() == False:
    NOME = input (" Nome Completo : ")
    if NOME == "":
        print (VERMELHO+  " Erro: Nome Não pode ser Vazio. " + RESET)
    elif NOME.replace(" ", "").isalpha() == False:
        print (VERMELHO +" Erro: O Nome deve conter apenas Letras. " + RESET)

CPF = ""
while len (CPF) != 11 or CPF.isdigit () == False:
    CPF = input (" CPF: (SOMENTE NÚMEROS) : ")
    if len (CPF) != 11 or CPF.isdigit () == False :
        print (VERMELHO + " Erro: CPF DEVE CONTER 11 NÚMEROS:" + RESET)

CARGO = ""
while CARGO == "" or CARGO.replace(" ", "").isalpha() == False:
    CARGO = input (" CARGO : ")
    if CARGO == "":
        print (VERMELHO + " Erro: Cargo Não pode ser Vazio. " + RESET)
    elif CARGO.replace(" ", "").isalpha() == False:
        print (VERMELHO +" Erro: O Cargo deve Conter apenas Letras." + RESET)

limpar_console()

# --> ENTRADA DE DADOS DE PAGAMENTO <--

print (AZUL + NEGRITO +"=========================================================" + RESET)
print (AZUL + NEGRITO +"=============== DADOS DA FOLHA DE PAGAMENTO =============" + RESET)
print (AZUL + NEGRITO +"=========================================================" + RESET)

# HORAS NORMAIS (HNOR)

HNOR = -1
while HNOR <= 0:
    try: 
        HNOR = float (input ("HORAS NORMAIS TRABALHADAS : "))
        if HNOR <= 0: 
            print (VERMELHO + "Erro: As Horas Normais Trabalhadas Deve ser maior que ZERO." + RESET)
    except:
                print  (VERMELHO + " Erro: Digite um Número Válido. " + RESET)
                HNOR = -1
                
# HORAS EXTRAS (HEX)

HEX = -1
while HEX < 0:
    try:
        HEX = float (input ("HORAS EXTRAS TRABALHADAS : "))
        if HEX < 0:
            print (VERMELHO + " Erro: Horas Extras Deve Ser Maior ou Maior ou Igual a ZERO. " + RESET)
    except:
        print (VERMELHO + " Erro: Digite um Número Válido. " + RESET)
        HEX = -1
        
# ADICIONAL DE HORAS EXTRAS (HE%)

HE = 0
if HEX > 0:
    HE = -1
    while HE < 0 or HE > 100:
        try:
            HE = float (input ("ADICIONAL DE HORAS EXTRAS % : "))
            if HE < 0 or HE > 100:
                print (VERMELHO + " Erro: O Adicional de Horas Extras Deve estar entre 0 e 100. " + RESET)
        except: 
            print (VERMELHO + " Erro: Digite um Número Válido." + RESET)
            HE = -1

# VALOR DA  HORA (VH)

VH = -1
while VH <= 0:
    try:
        VH = float (input("VALOR DA HORA : "))
        if VH <= 0:
            print (VERMELHO + " Erro: O Valor deve ser Maior que ZERO. " + RESET)
    except:
        print (VERMELHO + "Erro: Digite um Número Válido." + RESET)
        VH = -1

# DESCONTO GERAL  (DESC)

DESC = -1
while DESC < 0 or DESC > 100:
    try:
        DESC = float (input("DESCONTO GERAL % : "))
        if DESC < 0 or DESC > 100:
            print (VERMELHO + "Erro: DESCONTO % Deve Estar Entre 0 e 100. " + RESET)
    except: 
        print (VERMELHO + "Erro: Digite um Valor Válido. " + RESET)
        DESC = -1

limpar_console()

# PROCESSAMENTO DOS CALCULOS PRINCIPAIS

SALARIO_NORMAL      = HNOR * VH
ADICIONAL_EXTRA     = HEX * VH * (HE / 100)
SALARIO_EXTRA       = HEX * VH + ADICIONAL_EXTRA
SALARIO_BRUTO       = SALARIO_NORMAL + SALARIO_EXTRA
TOTAL_DESCONTO      = SALARIO_BRUTO * (DESC / 100)
SALARIO_LIQUIDO     = SALARIO_BRUTO - TOTAL_DESCONTO


# SAÍDA DO RECIBO ( COM CORES NOS LUGARES ESPECIFICOS )

print (AZUL + NEGRITO + "=======================================================")
print ("===== RECIBO DE PAGAMENTO DE TRABALHADOR HORISTA ======")
print ("=======================================================")
print (AZUL + NEGRITO + " NOME :", VERDE + NOME + RESET)
print (AZUL + NEGRITO + " CPF  :", VERDE + CPF + RESET)
print (AZUL + NEGRITO + " CARGO:", VERDE + CARGO + RESET)
print (AZUL + NEGRITO + " ------------------------------------------------------")
print (" Horas Normais               :", HNOR, "H")
print (" Horas Extras                :", HEX, "H")
print (" Adicional %                 :", HE, "%")
print (" Valor da Hora               : R$", round (VH, 2))
print (" Desconto                    :", VERMELHO + NEGRITO, DESC, "%", RESET)
print (AZUL + NEGRITO + " ------------------------------------------------------")
print (" Salario Normal              : R$", round (SALARIO_NORMAL, 2))
print (" Adicional de Hora Extra     : R$", round (ADICIONAL_EXTRA, 2))
print (" Total de Horas Extras       : R$", round (SALARIO_EXTRA, 2))
print (" ------------------------------------------------------")
print (" SALARIO BRUTO               : R$", round (SALARIO_BRUTO, 2))
print (" Descontos Gerais            : R$", VERMELHO + NEGRITO, round (TOTAL_DESCONTO, 2), RESET)
print (AZUL + NEGRITO + " ======================================================")
print (" SALARIO LIQUIDO             : R$", VERDE + NEGRITO, round (SALARIO_LIQUIDO, 2), RESET)
print (AZUL + NEGRITO + " ======================================================")

#FIM DO PROGRAMA FORMATADO COM CORES E TAMBÉM COM O CONSOLE FORMATADO (29/05/2026)
