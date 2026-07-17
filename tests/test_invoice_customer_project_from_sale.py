from odoo.addons.sale.tests.common import TestSaleCommon
from odoo.tests import tagged


@tagged("autoinfo_data_link_project", "post_install", "-at_install")
class TestInvoiceCustomerProjectFromSale(TestSaleCommon):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.customer_project = cls.env["project.project"].create({"name": "Customer Project"})

    def test_customer_project_from_sale_uses_sale_line_ids_when_invoice_origin_is_empty(self):
        self.assertIn("customer_project", self.env["sale.order"]._fields)
        self.assertIn("customer_project_from_sale", self.env["account.move"]._fields)

        order = self.env["sale.order"].create(
            {
                "partner_id": self.partner_a.id,
                "partner_invoice_id": self.partner_a.id,
                "partner_shipping_id": self.partner_a.id,
                "company_id": self.company_data["company"].id,
                "pricelist_id": self.company_data["default_pricelist"].id,
                "customer_project": self.customer_project.id,
                "order_line": [
                    (
                        0,
                        0,
                        {
                            "name": self.company_data["product_service_order"].name,
                            "product_id": self.company_data["product_service_order"].id,
                            "product_uom": self.company_data["product_service_order"].uom_id.id,
                            "product_uom_qty": 1.0,
                            "price_unit": 100.0,
                            "tax_id": False,
                        },
                    )
                ],
            }
        )
        order.action_confirm()

        invoice = order._create_invoices()
        self.assertTrue(invoice)
        invoice = invoice[:1]
        invoice.write({"invoice_origin": False})
        invoice.invalidate_cache(fnames=["customer_project_from_sale"])

        self.assertFalse(invoice.invoice_origin)
        self.assertTrue(invoice.invoice_line_ids.mapped("sale_line_ids"))
        self.assertEqual(invoice.customer_project_from_sale, self.customer_project)

    def test_customer_project_from_sale_supports_multiple_invoice_origins(self):
        first_order = self.env["sale.order"].create(
            {
                "partner_id": self.partner_a.id,
                "partner_invoice_id": self.partner_a.id,
                "partner_shipping_id": self.partner_a.id,
                "company_id": self.company_data["company"].id,
                "pricelist_id": self.company_data["default_pricelist"].id,
                "customer_project": self.customer_project.id,
                "order_line": [
                    (
                        0,
                        0,
                        {
                            "name": self.company_data["product_service_order"].name,
                            "product_id": self.company_data["product_service_order"].id,
                            "product_uom": self.company_data["product_service_order"].uom_id.id,
                            "product_uom_qty": 1.0,
                            "price_unit": 100.0,
                            "tax_id": False,
                        },
                    )
                ],
            }
        )
        first_order.action_confirm()

        invoice = first_order._create_invoices()[:1]
        invoice.write({"invoice_origin": "%s, %s" % (first_order.name, "SO-UNKNOWN")})
        invoice.invoice_line_ids.write({"sale_line_ids": [(5, 0, 0)]})
        invoice.invalidate_cache(
            fnames=["customer_project_from_sale", "invoice_origin"],
        )

        self.assertEqual(invoice.invoice_origin, "%s, %s" % (first_order.name, "SO-UNKNOWN"))
        self.assertFalse(invoice.invoice_line_ids.mapped("sale_line_ids"))
        self.assertEqual(invoice.customer_project_from_sale, self.customer_project)
