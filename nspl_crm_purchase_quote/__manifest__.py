{
    'name': 'Purchase Quote from CRM LEAD/Opportunity',
    'version': '19.0.1',
    'summary': 'Create Purchase Quotations directly from CRM Opportunities.',
    'description': """
Bridge the gap between CRM and Purchase by allowing users to create purchase quotations directly from opportunities. 
Easily add purchase product lines to CRM leads and convert them into purchase quotations seamlessly, reducing manual work 
and improving efficiency across sales and procurement workflows.
""",
    'category': 'Sales/CRM',
    'sequence': 2,
    'author': 'Namah Softech Private Limited',
    'maintainer': 'Namah Softech Private Limited',
    'contributors': 'Mohit Nare',
    'website': 'http://namahsoftech.com/',
    'license': 'OPL-1',
    'price': 9.99,
    'currency': 'USD',
    'support': 'support@namahsoftech.com',
    'depends': ['crm', 'purchase'],
    'data': [
        'views/crm_views.xml',
        'security/ir.model.access.csv',
    ],
    'images': ['static/description/img/banner.png'],
    'installable': True,
    'application': False,
    'auto_install': False,
}
