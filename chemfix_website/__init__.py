import base64

from odoo.tools import file_open

from . import controllers, models

HOME_URL = "/products"
MENUS = [("Products", "/"), ("About", "/about"), ("Services", "/services"), ("Contact", "/contact")]


def _read_image(name):
    with file_open(f"chemfix_website/static/src/img/{name}", "rb") as image:
        return base64.b64encode(image.read())


def post_init_hook(env):
    """Brand the default website and replace Odoo's starter menus."""
    website = env.ref("website.default_website", raise_if_not_found=False) or env["website"].search([], limit=1)
    if not website:
        return
    website.write({
        "name": "CHEMfix Construction Chemicals",
        "logo": _read_image("logo.png"),
        "favicon": _read_image("favicon.png"),
        "homepage_url": HOME_URL,
        "social_instagram": "https://www.instagram.com/chemfixconstruction",
    })
    root = website.menu_id
    # Only the starter entries go away; menus added by other apps are kept.
    root.child_id.filtered(lambda menu: menu.url in ("/", "/contactus")).unlink()
    for sequence, (name, url) in enumerate(MENUS, start=1):
        env["website.menu"].create({
            "name": name,
            "url": url,
            "parent_id": root.id,
            "website_id": website.id,
            "sequence": sequence,
        })


def uninstall_hook(env):
    env["website"].search([("homepage_url", "=", HOME_URL)]).write({"homepage_url": False})
