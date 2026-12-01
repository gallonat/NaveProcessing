"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""

EXPECTED_BAKE_TIME = 40

def bake_time_remaining(elapsed_bake_time):
    """Calculate the bake time remaining.
    
    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """
    return EXPECTED_BAKE_TIME - elapsed_bake_time

    


def preparation_time_in_minutes(number_of_layers):
    """Calcula o tempo de preparação em minutos

    Parâmetros:
        number_of_layers (int): o número de camadas que serão feitas
    Retorna:
        int: valor de camadas multiplicado por 2

    A função vai receber o número total de camadas da lasanha e multiplicar por 2, que é o tempo gasto para fazer uma camada de         lasanha
    """
    return number_of_layers * 2


def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calcula a quantidade de tempo que levou no total
    
    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.
        number_of_layers (int): Quantas camadas foram feitas

    Returns:
        int: A quantidade de tempo que passou.

    Soma o tempo de preparação com o tempo que já passou no forno.
    """
    return (number_of_layers*2)+elapsed_bake_time


