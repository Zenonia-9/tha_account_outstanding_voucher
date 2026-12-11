# -*- coding: utf-8 -*-
{
    'name': 'Outstanding Voucher Number Display',
    'version': '19.0.1.0.0',
    'category': 'Accounting/Accounting',
    'summary': 'Wrap full voucher numbers in outstanding debit and credit lines',
    'depends': ['account'],
    'assets': {
        'web.assets_backend': [
            'tha_account_outstanding_voucher/static/src/xml/account_payment.xml',
            'tha_account_outstanding_voucher/static/src/scss/account_payment.scss',
        ],
    },
    'author': 'Thein Htoo Aung',
    'license': 'LGPL-3',
    'installable': True,
    'application': False,
}
