from odoo import models


class AccountMove(models.Model):
    _inherit = 'account.move'

    def _compute_payments_widget_to_reconcile_info(self):
        super()._compute_payments_widget_to_reconcile_info()
        widgets = [
            (move, move.invoice_outstanding_credits_debits_widget)
            for move in self
            if move.invoice_outstanding_credits_debits_widget
        ]
        numbers = {
            voucher.id: voucher.name
            for voucher in self.browse(list({
                line['move_id']
                for _, widget in widgets
                for line in widget['content']
            }))
        }
        for move, widget in widgets:
            move.invoice_outstanding_credits_debits_widget = {
                **widget,
                'content': [
                    {**line, 'tha_voucher_number': numbers.get(line['move_id'])}
                    for line in widget['content']
                ],
            }
