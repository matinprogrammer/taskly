from django import template

register = template.Library()

@register.inclusion_tag("widgets/form_field.html")
def render_field(field):
    """
    Custom inclusion tag to render a form field with Bootstrap floating label.
    """
    return {"field": field}
