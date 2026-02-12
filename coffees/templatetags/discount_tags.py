from django import template
from decimal import Decimal, InvalidOperation

register = template.Library()


@register.filter
def discount_amount(price, percent):
    try:
        p = Decimal(price)
        pct = Decimal(percent)
    except (InvalidOperation, TypeError, ValueError):
        return ''
    amount = (p * pct / Decimal('100')).quantize(Decimal('0.01'))
    return amount


@register.filter
def discounted_price(price, percent):
    try:
        p = Decimal(price)
        pct = Decimal(percent)
    except (InvalidOperation, TypeError, ValueError):
        return ''
    amount = (p * pct / Decimal('100')).quantize(Decimal('0.01'))
    return (p - amount).quantize(Decimal('0.01'))


@register.filter
def currency(value, symbol='$'):
    try:
        v = Decimal(value)
    except (InvalidOperation, TypeError, ValueError):
        return value
    return f"{symbol}{v:.2f}"
