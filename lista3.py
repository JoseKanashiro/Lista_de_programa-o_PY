#TODAS AS SEGUINTES ATIVIDADES FORAM FEITAS SEM NENHUM AUXÍLIO DE INTELIGÊNCIA ARTIFICIAL
l = 1
while l == 1:
    l2 = 1
    print("[1] Operadores relacionais (Maioridade)")
    print("[2] Saldo bancário positivo")
    print("[3] Verificação de número par")
    print("[4] Operadores lógicos (Aprovação)")
    print("[5] Critério de empréstimo")
    print("[6] Acesso a parque de diversões")
    print("[7] Isenção de taxa de concusrso")
    print("[8] Desconto na compra")
    print("[9] Voto obrigatório")
    print("[10] Validação de programa")
    print("[0] Fechar programa")
    resposta1 = int(input("Qual utilidade deseja acessar? "))

    if resposta1 > 10 or resposta1 < 0:
        print("Por favor, digite um número válido!")
    else:
        if resposta1 == 0:
            l = 0
            l2 = 0

        elif resposta1 == 1:
            idade = int(input("Digite sua idade: "))
            if idade < 0:
                print("Digite um número válido!")
            else:
                if idade >= 18:
                    print("Você é maior de idade")
                else:
                    print("Você é menor de idade")

        elif resposta1 == 2:
            saldo = float(input("Qual o seu saldo atual no banco? "))
            if saldo < 0:
                print("Seu saldo é negativo")
            else:
                print("Seu saldo é positivo")

        elif resposta1 == 3:
            n = int(input("Digite seu número: "))
            if n % 2 == 0:
                print("Seu número é PAR")
            else:
                print("Seu número é ÍMPAR")

        elif resposta1 == 4:
            """A QUESTÃO ESTÁ ERRADA, POIS MEU SISTEMA DE VERIFICAÇÃO DE PRESENÇA NÃO FUNCIONA COMO O ESPERADO, EU NÃO QUIS USAR UM NÚMERO DE FALTAS FIXO,
              E A QUESTÃO NÃO FOI CORRIGIDA, ESSE FOI O MAIS LONGE QUE CONSEGUI CHEGAR"""
            faltas = int(input("Considerando que você teve aproximadamente 106 aulas nesse semestre, quantas dias você faltou? "))
            presenca = 106 - faltas
            tolerancia = presenca / 106 * 100
            print(tolerancia)
            if tolerancia > 75:
                print("REPROVADO por faltas")
            else:
                print("Digite as suas 3 notas:")
                n1 = float(input("Matemática: "))
                n2 = float(input("Português: "))
                n3 = float(input("Biologia: "))
                if n1 < 0 or n2 < 0 or n3 < 0:
                    print("Digite valores válidos")
                else:
                    total = n1 + n2 + n3
                    media = total / 3
                    if media >= 7:
                        print("APROVADO com", media)
                    else:
                        print("REPROVADO com", media)

        elif resposta1 == 5:
            salario = float(input("Qual o seu salário? "))
            nome = str(input("Possui nome limpo? [S][N] ")).strip().lower()
            if nome in ["não", "nao", "n"]:
                nome = 0
            elif nome in ['sim', 's']:
                nome = 1
            else:
                print("Por favor, digite uma resposta válida")
            if salario >= 2.500 and nome == 1:
                print("Você é elegível para realizar um empréstimo")
            else:
                print("Você não pode realizar um empréstimo")
    
        elif resposta1 == 6:
            idade = int(input("Qual a sua idade? "))
            h = float(input("Qual a sua altura? "))
            if idade > 12 and h >= 1.50:
                print("Você está apto a entrar no brinquedo")
            else:
                print("Você não pode entrar no brinquedo")

        elif resposta1 == 7:
            idade = int(input("Digite sua idade: "))
            desempregado = input("Você está desempregado? [S][N] ").strip().lower()
            if idade >= 65 or desempregado in ["sim", "s"]:
                print("Você tem direito à isenção da taxa")
            else:
                print("Você não tem direito à isenção da taxa")

        elif resposta1 == 8:
            valor = float(input("Digite o valor da compra: "))
            vip = input("O cliente é VIP? [S][N] ").strip().lower()
            if valor > 500 or vip in ["sim", "s"]:
                print("Cliente possui direito ao desconto")
            else:
                print("Cliente não possui direito ao desconto")

        elif resposta1 == 9:
            idade = int(input("Digite sua idade: "))
            if idade >= 18 and idade <= 69:
                print("O voto é obrigatório")
            else:
                print("O voto não é obrigatório")

        elif resposta1 == 10:
            a = float(input("Digite o lado A: "))
            b = float(input("Digite o lado B: "))
            c = float(input("Digite o lado C: "))
            if a < b + c and b < a + c and c < a + b:
                print("Os lados formam um triângulo")
            else:
                print("Os lados não formam um triângulo")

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
