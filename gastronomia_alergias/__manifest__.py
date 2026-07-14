{
    'name': 'Alergias Gastronómicas',
    'version': '18.0.1.0.0',
    'summary': 'Registro de alérgenos vinculados a recetas gastronómicas',
    'description': 'Módulo hijo que gestiona alérgenos y los asocia a una receta del recetario gastronómico.',
    'category': 'Education',
    'author': 'Franchesco',
    'depends': ['base', 'gastronomia_recetas'],
    'data': [
        'security/ir.model.access.csv',
        'views/alergia_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
