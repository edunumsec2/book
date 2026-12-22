from html import escape

from docutils import nodes
from docutils.parsers.rst import roles
from sphinx.util.osutil import relative_uri


def yearbadge_role(name, rawtext, text, lineno, inliner, options=None, content=None):
    year = text.strip()

    nth = {
        "1": "première",
        "2": "deuxième",
    }

    desc = f"Plan d’études vaudois de {nth.get(year, str(year) + "e")} année"

    env = inliner.document.settings.env
    src = relative_uri(
        env.docname,
        f"_static/pe_{year}.png",
    )

    html = (
        '<span class="yearbadge" '
        f'title="{escape(desc, quote=True)}">'
        f'<img src="{escape(src, quote=True)}" '
        f'alt="{escape(desc, quote=True)}"/>'
        "</span>"
    )

    return [nodes.raw("", html, format="html")], []


def setup(app):
    roles.register_local_role("yearbadge", yearbadge_role)
    return {"version": "1.0"}
