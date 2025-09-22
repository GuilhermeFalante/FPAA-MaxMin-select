# FPAA-MaxMin-select

## Descrição do projeto
Este projeto implementa o algoritmo **MaxMin Select** em Python, que encontra **simultaneamente o menor e o maior elemento de uma lista** usando a técnica de **divisão e conquista**. A lógica é dividir uma lista/array de números em subproblemas até alcançar casos triviais

### Lógica do algoritmo
O algoritmo **MaxMin Select** utiliza a estratégia de divisão e conquista para encontrar, ao mesmo tempo, o menor e o maior elemento de uma lista. A ideia central é dividir o problema em partes menores até chegar em situações simples, que podem ser resolvidas diretamente, e depois combinar os resultados para obter a resposta final.

1. **Caso base (1 elemento):** retorna esse elemento como menor e maior.  
2. **Caso base (2 elementos):** compara os dois e retorna o menor e o maior.  
3. **Divisão:** divide a lista em duas metades.  
4. **Recursão:** encontra o menor e o maior em cada metade.  
5. **Combinação:** compara os resultados das duas metades para achar o menor e o maior globais.  

Isso reduz o número de comparações em relação ao método ingênuo.

---
## Explicação do código linha a linha
### maxmin.py
```python
def maxmin_select(arr, esq, dir):  # Função recursiva

    if esq == dir:  # Caso base: apenas um elemento
        return arr[esq], arr[esq]  # Retorna o mesmo valor como menor e maior

    if dir == esq + 1:  # Caso base: dois elementos
        if arr[esq] < arr[dir]:  # Compara os dois elementos
            return arr[esq], arr[dir]  # Retorna (menor, maior)
        else:                          # cláusula else
            return arr[dir], arr[esq]  # Retorna (menor, maior) invertido

    mei = (esq + dir) // 2  # Divide o array ao meio
    min1, max1 = maxmin_select(arr, esq, mei)  # Encontra menor/maior da metade esquerda por meio de uma chamada recursiva
    min2, max2 = maxmin_select(arr, mei + 1, dir)  # Encontra menor/maior da metade direita por meio de uma chamada recursiva

    return min(min1, min2), max(max1, max2)  # Combina os resultados escolhendo o menor dos menores e o maior dos maiores

```

### main.py

```python
from maxmin import maxmin_select  # Importa a função maxmin_select do arquivo maxmin.py

def main():  # Função principal
    entrada = input("Digite os números separados por espaço: ")  # Pede ao usuário uma lista de números
    numeros = list(map(int, entrada.split()))  # Converte a entrada em uma lista de inteiros

    menor, maior = maxmin_select(numeros, 0, len(numeros) - 1)  # Chama a função para encontrar menor e maior

    print("Lista:", numeros)  # Mostra a lista original
    print(f"Menor elemento: {menor}")  # Exibe o menor elemento encontrado
    print(f"Maior elemento: {maior}")  # Exibe o maior elemento encontrado

if __name__ == "__main__":  # Garante que o programa só execute main() se rodar diretamente
    main()  # Chama a função principal
```
## Como executar o projeto

1. Clone este repositório:
   ```bash
   git clone https://github.com/seuusuario/trabalho_maxmin.git

   cd trabalho_maxmin
   ```
2.  Execute o programa:
```bash
   python main.py
```

3.  Será exibido no terminal sequencialmente:
 - Digite os números separados por espaço:
 - Lista:[2, 4, 5]
 - Menor elemento: 2
 - Maior elemento: 5

## Relatório Técnico

### Análise da complexidade assintótica por contagem de operações
O algoritmo **MaxMin Select** segue a estratégia de **divisão e conquista**, dividindo o problema em duas metades e combinando os resultados com um número reduzido de comparações.

Seja C(n) o número total de comparações para um array de tamanho n:
- **Caso base 1(C(1) = 0):** nenhuma comparação é necessária.  
- **Caso base 2(C(2) = 1):** é feita **1 comparação**.  
- **Caso Geral (n > 2):**
- O algoritmo divide o problema em duas metades de tamanho aproximadamente igual:

- Divide o array em duas partes: n/2 elementos cada

- Resolve recursivamente cada metade: 2 × C(n/2) comparações

- Combina os resultados: 2 comparações (min1 vs min2 e max1 vs max2)


\[C(n) = 2C(n/2) + 2, \quad n > 2\] 

Logo, podemos concluir que o número de comparações feitas aumentam linearmente depois da execução do algoritmo.
---

### Análise da complexidade assintótica pela aplicação do Teorema Mestre

O algoritmo MaxMin Select segue a estratégia de divisão e conquista, e sua complexidade pode ser analisada usando o Teorema Mestre. A relação de recorrência para este algoritmo é:

$$
T(n) = 2T\left(\frac{n}{2}\right) + O(1)
$$

Verificamos que:
- a sendo igual à 2
- b sendo igual à 2
- f(n) sendo igual à O(1)

### Agora podemos aplicar o teorema mestre:
Calculamos: log 𝑏 𝑎 = log2 2 = 1

Como d = 0 < 1, aplicamos o Caso 1 do Teorema Mestre:
T(n) = O(n^log_b(a)) = O(n^1) = O(n)

### Resumo

- Melhor caso: O(n)

- Pior caso: O(n)

- Caso médio: O(n)

O algoritmo é eficiente pois encontra simultaneamente o menor e o maior elemento com complexidade linear.
## Diagrama visual

![GrafoDeFluxo](./assets/diagramaVisual.png)

## Referências

PUC Minas - Análise de complexidade de algoritmos (PDF).  
Disponível em: [https://github.com/joaopauloaramuni/fundamentos-de-projeto-e-analise-de-algoritmos/blob/main/PDF/AULA%2001_Análise%20de%20complexidade%20de%20algoritmos.pdf](https://github.com/joaopauloaramuni/fundamentos-de-projeto-e-analise-de-algoritmos/blob/main/PDF/AULA%2001_Análise%20de%20complexidade%20de%20algoritmos.pdf). 
