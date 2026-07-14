{
    'name': 'Recetario Gastronómico',
    'version': '18.0.1.0.0',
    'summary': 'Módulo para gestionar recetas gastronómicas',
    'description': 'Módulo para la gestión de un recetario gastronómico.',
    'category': 'Education',
    'author': 'Franchesco',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'data/ir_sequence.xml',
        'views/recetas_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
