from odoo import models, fields, api

class CrmPurchaseLine(models.Model):
    _name = 'crm.purchase.line'
    _description = 'CRM Purchase Quotation Line'

    lead_id = fields.Many2one('crm.lead', string="Opportunity", required=True, ondelete="cascade")
    vendor_id = fields.Many2one('res.partner', string="Vendor", domain="[('supplier_rank', '>', 0)]")
    product_id = fields.Many2one('product.product', string="Product", required=True)
    name = fields.Char(string="Description")
    product_qty = fields.Float(string="Quantity", default=1.0)
    product_uom = fields.Many2one('uom.uom', string="Unit of Measure")
    price_unit = fields.Float(string="Unit Price")

    @api.onchange('product_id')
    def _onchange_product_id(self):
        for line in self:
            if line.product_id:
                line.name = line.product_id.name
                line.product_uom = line.product_id.uom_po_id.id
                vendor = line.vendor_id or line.lead_id.partner_id
                seller = line.product_id._select_seller(
                    partner_id=vendor,
                    quantity=line.product_qty,
                    date=None,
                    uom_id=line.product_id.uom_po_id
                )
                if seller and seller.price:
                    line.price_unit = seller.price
                else:
                    line.price_unit = line.product_id.standard_price
