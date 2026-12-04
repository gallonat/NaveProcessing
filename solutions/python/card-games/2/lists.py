"""Functions for tracking poker hands and assorted card tasks.

Python list documentation: https://docs.python.org/3/tutorial/datastructures.html
"""


def get_rounds(number):
    """Create a list containing the current and next two round numbers.

    Parameters:
        number (int): The current round number.

    Returns:
        list: The current round number and the two that follow.
    """
    num = number
    list = [num, num+1, num+2]
    
    return list

def concatenate_rounds(rounds_1, rounds_2):
    """Concatenate two lists of round numbers.

    Parameters:
        rounds_1 (list): The first rounds played.
        rounds_2 (list): The second group of rounds played.

    Returns:
        list:  All rounds played.
    """
    rounds_one = rounds_1
    rounds_two = rounds_2
    list = rounds_one + rounds_two
    return list

def list_contains_round(rounds, number):
    """Check if the list of rounds contains the specified number.

    Parameters:
        rounds (list): The rounds played.
        number (int): The round number.

    Returns:
        bool: Was the round played?
    """
    was_played = False
    if number in rounds:
        was_played = True

    return was_played

def card_average(hand):
    """Calculate and returns the average card value from the list.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        float: The average value of the cards in the hand.
    """
    
    media = sum(hand)/len(hand)
    return media

def approx_average_is_average(hand):
    """Return if the (average of first and last card values) OR ('middle' card) == calculated average.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Does one of the approximate averages equal the `true average`?
    """
    numbers = hand
    list = [numbers[0], numbers[-1]]
    average_first_last = card_average(list)
    calculated_average = card_average(numbers)
    true_average = False

    numbers.sort()
    mediana = numbers[len(numbers) // 2]

    if (average_first_last == calculated_average) or (mediana == calculated_average):
        true_average = True
    return true_average

def average_even_is_average_odd(hand):
    """Return if the (average of even indexed card values) == (average of odd indexed card values).

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Are the even and odd averages equal?
    """
    even_list = []
    odd_list = []
    equal_averages = False
    
    for index, number in enumerate(hand):
        if (index%2) == 0:
            even_list.append(number)
        else:
            odd_list.append(number)

    average_even = card_average(even_list)
    average_odd = card_average(odd_list)

    if average_odd == average_even:
        equal_averages = True

    return equal_averages

def maybe_double_last(hand):
    """Multiply a Jack card value in the last index position by 2.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        list: The hand with Jacks (if present) value doubled.
    """
    last_value = hand[-1]
    if last_value == 11:
        hand[-1] = 22
    return hand
