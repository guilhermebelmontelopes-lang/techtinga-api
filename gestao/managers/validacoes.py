from datetime import date

from django.core.exceptions import ValidationError


def validar_data(valor, nome):
    # aceita uma data pronta ou um texto no formato AAAA-MM-DD
    if isinstance(valor, date):
        return valor
    try:
        return date.fromisoformat(valor)
    except (TypeError, ValueError):
        raise ValidationError(f'Data de {nome} inválida. Use o formato AAAA-MM-DD.')
