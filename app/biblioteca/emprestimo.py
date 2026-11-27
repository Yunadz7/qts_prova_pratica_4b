def calcular_multa_atraso(dias_atraso):
    if dias_atraso <= 0:
        return 0.0
    elif dias_atraso <= 7:
        return round (dias_atraso * 1.50, 2)

    else:
        return round(dias_atraso * 3.00 + 5.00, 2)