# Verison 0.1.0
def danoVisual():
    print("Calculadora para dano para MHFU")
    while True:
        try:
            print("\nUtilize apenas números INTEIRO!")
            fakeDamage = int(input("Digite o dano visual da sua arma: "))
            return fakeDamage
        except ValueError:
            print("Utilize apenas números! INTEIROS!!\n")


def danoReal(fakeDamage):
    while True:
        try:
            print("Selecione um das classes abaixo: ")
            print("""[1] Longsword / Greatsword\n[2] Sword and Shield / Dual Blades\n[3] Hammer / Hunting Horn\n[4] Lance / Gunlance""")
            while True:
                try:
                    classWeapon = int(input("Qual a classe selecionada?: "))
                    if classWeapon == 1:
                        trueDamage = fakeDamage / 4.8
                        return trueDamage
                    elif classWeapon == 2:
                        trueDamage = fakeDamage / 1.4
                        return trueDamage
                    elif classWeapon == 3:
                        trueDamage = fakeDamage / 2.3
                        return trueDamage
                    elif classWeapon == 4:
                        trueDamage = fakeDamage / 5.2
                        return trueDamage
                except ValueError:
                    print("Valor digitado inválido!")
        except ValueError:
            print("Isso não é uma das classes citadas")


def danoNitidez(trueDamage):
    print("\nAgora vamos adicionar o bônus de nitidez a sua arma!")
    print("\nPor favor, indique qual a sua sharp:")
    print("[1] Vermelha\n[2] Laranja\n[3] Amarelo\n[4] Verde\n[5] Azul\n[6] Branca\n[7] Roxa")
    while True:
        try:
            sharp = int(input("Informe a sua nitidez: "))
            if sharp == 1:
                trueDamage = trueDamage * 0.5
                return trueDamage
            elif sharp == 2:
                trueDamage = trueDamage * 0.75
                return trueDamage
            elif sharp == 3:
                trueDamage = trueDamage * 1
                return trueDamage
            elif sharp == 4:
                trueDamage = trueDamage * 1.125
                return trueDamage
            elif sharp == 5:
                trueDamage = trueDamage * 1.25
                return trueDamage
            elif sharp == 6:
                trueDamage = trueDamage * 1.3
                return trueDamage
            elif sharp == 7:
                trueDamage = trueDamage * 1.5
                return trueDamage
        except ValueError:
            print("Não foi selecionada nenhuma das alternativas. Tente novamente!\n")
            print("[1] Vermelha\n[2] Laranja\n[3] Amarelo\n[4] Verde\n[5] Azul\n[6] Branca\n[7] Roxa")


def danoCritico(trueDamage):
    print("\nVamos calcular o seu dano de Affinity:")
    while True:
        try:
            afinidade = str(input("Digite a sua afinidade: ")).strip()
            afinidade = afinidade.replace("%", "")
            afinidade = int(afinidade)
            if afinidade < 0:
                afinidade = str(afinidade)
                afinidade = afinidade.replace("-", "")
                afinidade = int(afinidade)
                trueDamage = trueDamage*((afinidade/100)*0.75)
                return trueDamage
            else:
                trueDamage = trueDamage*(((afinidade/100)*0.25)+1)
                return trueDamage
        except ValueError:
            print("Isso não é uma Affinity do game! Tente novamente\n")


def teste(trueDamage):
    print("Seu dano atual é: {:.0f}".format(trueDamage))


danoViewer = danoVisual()
danoTrue = danoReal(danoViewer)
danoSharp = danoNitidez(danoTrue)
danoAffinity = danoCritico(danoSharp)
teste = teste(danoAffinity)