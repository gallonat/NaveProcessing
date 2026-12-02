"""Functions to prevent a nuclear meltdown."""
TEMPERATURA_MAXIMA = 800
NUMERO_NEUTRONS_NECESSARIOS = 500
PRODUTO_NEUTRONS_SEGUNDO = 500000

def is_criticality_balanced(temperature, neutrons_emitted):
    """Functions to prevent a nuclear meltdown."""
    if temperature < TEMPERATURA_MAXIMA and neutrons_emitted > NUMERO_NEUTRONS_NECESSARIOS and (temperature * neutrons_emitted) < PRODUTO_NEUTRONS_SEGUNDO:
        return True
    return False

def reactor_efficiency(voltage, current, theoretical_max_power):
    """Functions to prevent a nuclear meltdown."""
    generated_power = voltage * current
    percentual = (generated_power/theoretical_max_power)*100
    color = "black"

    if percentual >= 80.0:
        color = "green"
    elif  80.0 > percentual >= 60.0:
        color = "orange"
    elif 60.0 > percentual >= 30.0:
        color = "red"

    return color

def fail_safe(temperature, neutrons_produced_per_second, threshold):
    """Functions to prevent a nuclear meltdown."""
    base_percentual = ((temperature * neutrons_produced_per_second)*100)/threshold   
    status = "DANGER"
    
    if base_percentual < 90.0:
        status = "LOW"
    elif 110.0 >= base_percentual >=  90.0:
        status = "NORMAL"
    return status

