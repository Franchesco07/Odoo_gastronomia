{
    'name': 'Ingredientes Gastronómicos',
    'version': '18.0.1.0.0',
    'summary': 'Catálogo de ingredientes vinculados a recetas gastronómicas',
    'description': 'Módulo hijo que gestiona ingredientes con cantidad y unidad asociados a recetas del recetario gastronómico.',
    'category': 'Education',
    'author': 'Franchesco',
    'depends': ['base', 'gastronomia_recetas'],
    'data': [
        'security/ir.model.access.csv',
        'data/ir_sequence.xml',
        'views/ingrediente_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
