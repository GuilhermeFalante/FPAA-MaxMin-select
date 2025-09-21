from maxmin import maxmin_select

def main():
    
    entrada = input("Digite os números separados por espaço: ")
    numeros = list(map(int, entrada.split()))

    menor, maior = maxmin_select(numeros, 0, len(numeros) - 1)

    print("Lista:", numeros)
    print(f"Menor elemento: {menor}")
    print(f"Maior elemento: {maior}")

if __name__ == "__main__":
    main()
