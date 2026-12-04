"""Functions to help play and score a game of blackjack.

How to play blackjack:    https://bicyclecards.com/how-to-play/blackjack/
"Standard" playing cards: https://en.wikipedia.org/wiki/Standard_52-card_deck
"""
LISTA = ["J","Q","K"]

def value_of_card(card):
    """Determine the scoring value of a card.

    Parameters:
        card (str): The given card.

    Returns:
        int: The value of a given card.  See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 1
        3.  '2' - '10' = numerical value.
    """
    value_of_card = 0
    
    if card in LISTA:
        value_of_card = 10
    elif card == "A":
        value_of_card = 1
    else:
        value_of_card = int(card)
    return value_of_card

def higher_card(card_one, card_two):
    """Determine which card has a higher value in the hand.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 1
        3.  '2' - '10' = numerical value.

    Returns:
        str or tuple: The resulting tuple contains both cards if they are of equal value.
    """
    valor_um = value_of_card(card_one)
    valor_dois = value_of_card(card_two)
    
    maior = valor_um

    if maior < valor_dois:
        maior = card_two
    elif maior == valor_dois:
        return card_one, card_two
    else:
        maior = card_one
        
    return maior  

def value_of_ace(card_one, card_two):
    """Calculate the most advantageous value for an upcoming ace card.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 11 (if already in hand)
        3.  '2' - '10' = numerical value.

    Returns:
        int: Either 1 or 11, which is the value of the upcoming ace card.
    """    

    value_one = card_one
    value_two = card_two
    value_ace = 1
    
    if value_one in LISTA:
        value_one = 10
    elif value_one == "A":
        value_one = 11
    if value_two in LISTA:
        value_two = 10
    elif value_two == "A":
        value_two = 11    
    
    soma = int(value_two) + int(value_one)
    
    if (soma + 10) <= 21:
        value_ace = 11
    
    return value_ace


def is_blackjack(card_one, card_two):
    """Determine if the hand is a 'natural' or 'blackjack'.

    Parameters:
        card_one (str): First card dealt in the hand.  See below for values.
        card_two (str): Second card dealt in the hand. See below for values.

        1.  'J', 'Q', or 'K' (otherwise known as "face cards") = 10
        2.  'A' (ace card) = 11 (if already in hand)
        3.  '2' - '10' = numerical value.

    Returns:
        bool: Is the hand is a blackjack (two cards worth 21).
    """
    value_one = card_one
    value_two = card_two
    blackjack = False
    
    if value_one in LISTA:
        value_one = 10
    elif value_one == "A":
        value_one = 11
    if value_two in LISTA:
        value_two = 10
    elif value_two == "A":
        value_two = 11    
    
    soma = int(value_two) + int(value_one)
    
    if soma == 21:
        blackjack = True
    
    return blackjack


def can_split_pairs(card_one, card_two):
    """Determine if a player can split their hand into two hands.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

   Returns:
        bool: Can the hand be split into two pairs? (i.e. cards are of the same value).
    """

    value_one = card_one
    value_two = card_two
    split = False
    
    if value_one in LISTA:
        value_one = 10
    elif value_one == "A":
        value_one = 11
    if value_two in LISTA:
        value_two = 10
    elif value_two == "A":
        value_two = 11    
    
    
    
    if value_one == value_two:
        split = True
    
    return split


def can_double_down(card_one, card_two):
    """Determine if a blackjack player can place a double down bet.

    Parameters:
        card_one (str): First card in the hand.
        card_two (str): Second card in the hand.

    Returns:
        bool: Can the hand can be doubled down? (i.e. totals 9, 10 or 11 points).
    """

    value_one = card_one
    value_two = card_two
    double = False
    
    if value_one in LISTA:
        value_one = 10
    elif value_one == "A":
        value_one = 1
    if value_two in LISTA:
        value_two = 10
    elif value_two == "A":
        value_two = 1    
    
    soma = int(value_two) + int(value_one)
    
    if (soma == 9) or (soma == 10) or (soma == 11):
        double = True
    
    return double
