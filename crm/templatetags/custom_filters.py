from django import template

register = template.Library()

@register.filter()
def comma_separator(value):
    return f"{value:,}"