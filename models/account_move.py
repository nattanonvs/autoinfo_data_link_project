from odoo import api, models


class AccountMove(models.Model):
    _inherit = "account.move"

    def _get_origin_sale_order_names(self):
        self.ensure_one()
        return [
            origin_name.strip()
            for origin_name in (self.invoice_origin or "").split(",")
            if origin_name.strip()
        ]

    @api.depends(
        "invoice_line_ids.sale_line_ids.order_id.customer_project",
        "invoice_origin",
        "move_type",
        "company_id",
    )
    def _compute_value_from_sale_order(self):
        for invoice in self:
            project = invoice.invoice_line_ids.mapped("sale_line_ids.order_id.customer_project")[:1]
            if project:
                invoice.customer_project_from_sale = project
                continue

            invoice.customer_project_from_sale = False
            if invoice.move_type == "out_invoice" and invoice.invoice_origin:
                origin_names = invoice._get_origin_sale_order_names()
                if not origin_names:
                    continue
                sale_order = self.env["sale.order"].search(
                    [
                        ("name", "in", origin_names),
                        ("company_id", "=", invoice.company_id.id),
                    ],
                    limit=1,
                )
                if sale_order:
                    invoice.customer_project_from_sale = sale_order.customer_project
