#TODAS AS SEGUINTES ATIVIDADES FORAM FEITAS SEM NENHUM AUXÍLIO DE INTELIGÊNCIA ARTIFICIAL
l = 1
while l == 1:
    l2 = 1
    print("[1] Soma de dois números")
    print("[2] Antecessor e Sucessor")
    print("[3] Dobro e terça parte")
    print("[4] Média de três notas")
    print("[5] Velocidade média")
    print("[6] Consumo médio de combustível")
    print("[7] Área e perímetro de retângulo")
    print("[8] Área de um triângulo")
    print("[9] Conversão de moeda")
    print("[10] Conversão de temperatura")
    print("[0] Fechar programa")
    resposta1 = int(input("Qual utilidade deseja acessar? "))

    if resposta1 > 10 or resposta1 < 0:
        print("Por favor, digite um número válido!")
    else:
        if resposta1 == 0:
            l = 0
            l2 = 0

        elif resposta1 == 1:
            n1 = float(input("Digite o primeiro número: "))
            n2 = float(input("Digite o segundo número: "))
            soma = n1 + n2
            print("A soma dos seus números é:", n1 + n2)

        elif resposta1 == 2:
            n = int(input("Digite seu número "))
            print("O Antecessor de", n, "é", n - 1, "e seu sucessor é", n + 1)

        elif resposta1 == 3:
            n = float(input("Digite seu número "))
            print("O dobro de", n, "é", n * 2, "e um terço de", n, "é", n / 3)

        elif resposta1 == 4:
            print("Digite as suas 3 notas números")
            n1 = float(input(""))
            n2 = float(input(""))
            n3 = float(input(""))
            total = n1 + n2 + n3
            media = total / 3
            print("A média dos seus números é", media)

        elif resposta1 == 5:
            dist = float(input("Qual a distância percorrida pelo carro em quilômetros? "))
            tempo = float (input("Em quantas horas essa distância foi percorrida? "))
            if dist < 0:
                print("Impossível!")
            elif tempo < 0:
                print("Impossível!")
            else :
                vm = dist / tempo
                print("A velocidade média do trajeto foi de", vm)
    
        elif resposta1 == 6:
            dist = float(input("Qual a distância percorrida pelo carro em quilômetros? "))
            consumo = float(input("Quantos litros de combustível foram usados durante o percurso? "))
            if dist < 0:
                print("Impossível!")
            elif consumo < 0:
                print("Impossível!")
            else:
                cm = dist / consumo
                print("O carro fez em média", cm, "por litro")

        elif resposta1 == 7:
            print("Digite os dados do retângulo:")
            b = float(input("Base: "))
            h = float(input("Altura: "))
            per = b * 2 + h * 2
            print("A área do seu retângulo é", b * h)
            print("E o perímetro do seu retângulo é", per)

        elif resposta1 == 8:
            print("Digite os dados do triângulo:")
            b = float(input("Base: "))
            h = float(input("Altura: "))
            area = (b * h) / 2
            print("A área do triângulo é", area)

        elif resposta1 == 9:
            real = float(input("Qunatos reais gostaria de converter para dólar?"))
            dol = float(5.18)
            if real < 0:
                print("Digite um número válido!")
            else:
                print(real, "reais em dólar dá", real / dol, "em dólares americanos")

        elif resposta1 == 10:
            c = float(input("Digite os graus um Celsius para converter em Fahrenheit "))
            conv = (c * 9/5) + 32
            print(c, "graus Celsius são", conv, "em Fahrenheit")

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
