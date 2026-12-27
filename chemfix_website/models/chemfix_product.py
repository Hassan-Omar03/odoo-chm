from odoo import fields, models


class ChemfixProduct(models.Model):
    _name = "chemfix.product"
    _description = "CHEMfix Product Family"
    _inherit = ["image.mixin"]
    _order = "sequence, id"

    name = fields.Char(required=True, translate=True)
    description = fields.Text(translate=True)
    sequence = fields.Integer(default=100)
    active = fields.Boolean(default=True, help="Archived products are hidden from the website.")
