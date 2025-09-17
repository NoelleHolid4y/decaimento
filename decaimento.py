


def main():
    massa_inicial = float(input("Digite a massa inicial estimada (g):"))
    massa_final = float(input("Digite a massa final (g):"))
    meia_vida = float(input("Digite a meia-vida (anos):"))
    num_meia_vidas = 0

    while massa_inicial > massa_final:
        massa_antes = massa_inicial
        massa_inicial /= 2
        num_meia_vidas_exato = num_meia_vidas
        num_meia_vidas += 1
        if massa_inicial < massa_final:
            decimal = (massa_antes - massa_final) / (massa_antes - massa_inicial)
            num_meia_vidas_exato = (num_meia_vidas - 1) + decimal

        print(massa_inicial)
    
    
    tempo_decorrido1 = int(int(num_meia_vidas_exato) * meia_vida)
    tempo_decorrido2 = int(num_meia_vidas * meia_vida)

    print(f"meia_vidas: {num_meia_vidas}")

    print(f"Estimo que a idade procurada está entre {tempo_decorrido1} e {tempo_decorrido2} anos")


if __name__ == "__main__":
    main()