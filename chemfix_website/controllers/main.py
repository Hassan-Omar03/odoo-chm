from markupsafe import Markup

from odoo import http
from odoo.http import request
from odoo.tools import email_normalize

MAX_LENGTH = {"name": 200, "email": 200, "website": 300, "message": 10000}


class ChemfixWebsite(http.Controller):

    @http.route("/products", type="http", auth="public", website=True, sitemap=True)
    def products(self, **kwargs):
        return request.render("chemfix_website.page_products", {
            "products": request.env["chemfix.product"].search([]),
        })

    @http.route("/contact", type="http", auth="public", website=True, sitemap=True, methods=["GET"])
    def contact(self, sent=None, **kwargs):
        return request.render("chemfix_website.page_contact", {"values": {}, "sent": sent == "1"})

    @http.route("/contact/submit", type="http", auth="public", website=True, sitemap=False, methods=["POST"])
    def contact_submit(self, **post):
        # Hidden field: people leave it empty, bots tend to fill it in.
        if post.get("company_fax"):
            return request.redirect("/contact?sent=1#message-form")

        values = {key: (post.get(key) or "").strip()[:size] for key, size in MAX_LENGTH.items()}
        error = None
        if not (values["name"] and values["email"] and values["message"]):
            error = "Please complete all required fields."
        elif not email_normalize(values["email"]):
            error = "Please enter a valid email address."
        if error:
            return request.render("chemfix_website.page_contact", {"values": values, "error": error})

        self._create_lead(values)
        self._queue_notification(values)
        return request.redirect("/contact?sent=1#message-form")

    def _create_lead(self, values):
        body = Markup("<p>%s</p>") % Markup("<br/>").join(values["message"].splitlines())
        return request.env["crm.lead"].sudo().create({
            "name": f"Website enquiry: {values['name']}",
            # An opportunity shows up in the pipeline even when the Leads option is off.
            "type": "opportunity",
            "contact_name": values["name"],
            "email_from": values["email"],
            "website": values["website"],
            "description": body,
            "company_id": request.website.company_id.id,
            "user_id": False,
        })

    def _queue_notification(self, values):
        recipients = request.env["ir.config_parameter"].sudo().get_param("chemfix_website.contact_recipients")
        if not recipients:
            return
        body = Markup(
            "<p><b>Name:</b> %s<br/><b>Email:</b> %s<br/><b>Website:</b> %s</p><p>%s</p>"
        ) % (
            values["name"], values["email"], values["website"] or "No website provided",
            Markup("<br/>").join(values["message"].splitlines()),
        )
        # Left in the outgoing queue so a mail server problem never breaks the form.
        request.env["mail.mail"].sudo().create({
            "subject": f"Website enquiry from {' '.join(values['name'].split())}",
            "email_to": recipients,
            "reply_to": email_normalize(values["email"]),
            "body_html": body,
        })
