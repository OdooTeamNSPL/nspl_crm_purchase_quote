from odoo import models, fields, api
from odoo.exceptions import UserError

class CrmLead(models.Model):
    _inherit = 'crm.lead'

    purchase_line_ids = fields.One2many('crm.purchase.line', 'lead_id', string="Purchase Lines")
    purchase_order_ids = fields.One2many('purchase.order', 'opportunity_id', string="Purchase Orders")
    purchase_order_count = fields.Integer(string="RFQ Count", compute="_compute_purchase_order_count")

    @api.depends('purchase_order_ids')
    def _compute_purchase_order_count(self):
        for lead in self:
            lead.purchase_order_count = len(lead.purchase_order_ids)

    def action_create_rfq(self):
        PurchaseOrder = self.env['purchase.order']
        for lead in self:
            vendor_lines = {}
            for line in lead.purchase_line_ids:
                if line.vendor_id:
                    vendor_lines.setdefault(line.vendor_id.id, []).append(line)

            for vendor_id, lines in vendor_lines.items():
                PurchaseOrder.create({
                    'partner_id': vendor_id,
                    'origin': lead.name,
                    'opportunity_id': lead.id,
                    'order_line': [
                        (0, 0, {
                            'product_id': l.product_id.id,
                            'name': l.name or l.product_id.name,
                            'product_qty': l.product_qty,
                            'product_uom_id': l.product_uom.id or l.product_id.uom_id.id,

                            'price_unit': l.price_unit,
                            'date_planned': fields.Datetime.now(),
                        }) for l in lines
                    ]
                })

        return {
            'type': 'ir.actions.client',
            'target': 'current',
            'tag': 'reload',
        }

    def action_view_rfq(self):
        self.ensure_one()
        action = self.env.ref('nspl_crm_purchase_quote.action_view_purchase_rfq').sudo().read()[0]
        action['domain'] = [('id', 'in', self.purchase_order_ids.ids)]
        action['context'] = {'default_opportunity_id': self.id}
        return action


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    opportunity_id = fields.Many2one('crm.lead', string="Opportunity")
