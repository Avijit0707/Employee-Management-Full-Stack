import datetime
from django import template

register=template.Library()

@register.simple_tag(name="today")
def get_date():
    n=datetime.datetime.now()
    return n


# templeatfilter
@register.filter(name="quotes")
def quotes (value):
    return '"' + str(value) + '"'