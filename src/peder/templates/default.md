# {{ project.name }} - Knowning Issues
{% for docstring in project.docstrings %}
## {{ docstring.title }}
__{{ docstring.module_path }}__
{{ docstring.body }}
{% endfor %}
