#TODAS AS SEGUINTES ATIVIDADES FORAM FEITAS SEM NENHUM AUXÍLIO DE INTELIGÊNCIA ARTIFICIAL
l = 1
while l == 1:
    l2 = 1
    print("[1] Cálculo de IMC")
    print("[2] Idade em dias")
    print("[3] Reajuste salarial")
    print("[4] Desconto simples em produto")
    print("[5] Cálculo de salário líquido")
    print("[6] Divisão de conta de pizzaria")
    print("[7] Juros simples")
    print("[8] Troca de valores")
    print("[9] Formação de grupos")
    print("[10] Conversão em minutos")
    print("[0] Fechar programa")
    resposta1 = int(input("Qual utilidade deseja acessar? "))

    if resposta1 > 10 or resposta1 < 0:
        print("Por favor, digite um número válido!")
    else:
        if resposta1 == 0:
            l = 0
            l2 = 0

        elif resposta1 == 1:
            h = float(input("Qual a sua altura em metros? "))
            p = float(input("Quanto você pesa em kilos? "))
            if h <=0 or p <= 0:
                print("Impossível!")
            else:
                imc = p / h ** 2
                print("Seu índice de massa corporal é", imc)

        elif resposta1 == 2:
            print("Digite sua idade expressa em anos, meses e dias:")
            a = int(input("anos: "))
            m = int(input("meses: "))
            d = int(input("dias: "))
            tda = a * 365
            tdm = m * 30
            total = tda + tdm + d
            if a <= 0:
                print("mentira")
            elif m == 0 and d == 0:
                print("Feliz aniversário! Você tem", total, "dias de idade!")
            else:
                print("Você tem", total, "dias de idade!")

        elif resposta1 == 3:
            sal = float(input("Qual seu salário atual? "))
            aum = float(input("De quantos '%' será o seu aumento? "))
            vf = sal + sal * aum / 100

            print("Se você receber um almento salarial de", aum, "% passará a receber", vf)

        elif resposta1 == 4:
            po = float(input("Qual o preço do produto em promoção? "))
            des = int(input("De quantos % é esse desconto? "))
            if des >= 100:
                print("É de graça!")
            else:
                desfin = po - po * des / 100
                print("O produto está custando", desfin)

        elif resposta1 == 5:
            sal = float(input("Qual seu salário atual? "))
            imp = sal * 8 / 100
            print("Considerando o INSS a 8%, seu salário líquido é de", sal - imp)
    
        elif resposta1 == 6:
            total = float(input("Qual o valor da conta a dividir? "))
            pess = int(input("Por quantas pessoas a conta será dividida? "))
            if total < 0 or pess <= 0:
                print("Digite valores válidos!")
            else:
                print("Cada pessoa pagará", total / pess)

        elif resposta1 == 7:
            compra = float(input("Qual o valor da compra? "))
            taxa = float(input("Quanto de juros na sua compra em porcentagem? "))
            tempo = int(input("Por quantos meses você pagará as parcelas? "))
            if compra < 0 or taxa < 0 or tempo <= 0:
                print("Digite valores válidos!")
            else:
                juros = compra * taxa / 100
                compratot = compra + juros
                print("A compra com juros resultou em um total de", compratot, "você pagará", compratot / tempo, "por mês")

        elif resposta1 == 8:
            a = int(input("Digite A "))
            b = int(input("Digite B "))
            c = a
            a = b
            b = c
            print(a, b)

        elif resposta1 == 9:
            alunos = int(input("Quantos alunos são? "))
            print(alunos // 4, "grupos são formados, enquanto", alunos % 4, "alunos sobram")

        elif resposta1 == 10:
            tempo = int(input("Digite a quatidade de minutos: "))
            if tempo < 0:
                print("Digite um número válido!")
            else:
                horas = tempo // 60
                minutos = tempo % 60
                print(tempo, "são aproximadamente", horas, "hora(s) e", minutos, "minutos")

        while l2 == 1:
            print("[S] [N]")
            resposta2 = str(input("Deseja utilizar outra função? ")).strip().lower()

            if resposta2 in ["não", "nao", "n"]:
                l = 0
                l2 = 0
            elif resposta2 in ["Sim", "s"]:
                l2 = 0
            else:
                print("Por favor, digite uma resposta válida!")

print("Obrigado por usar, volte sempre!")
