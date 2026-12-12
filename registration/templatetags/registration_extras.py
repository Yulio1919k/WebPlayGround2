from django import template

register = template.Library()


@register.filter
def add_class(field, css):
    """Agrega clases CSS al widget de un campo: {{ form.email|add_class:'form-control' }}"""
    existing = field.field.widget.attrs.get('class', '')
    return field.as_widget(attrs={'class': f'{existing} {css}'.strip()})
