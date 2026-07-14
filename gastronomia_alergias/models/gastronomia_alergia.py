from odoo import api, fields, models
from odoo.exceptions import ValidationError


class GastronomiaAlergia(models.Model):
    _name = 'gastronomia.alergia'
    _description = 'Alérgeno Gastronómico'
    _order = 'codigo asc'

    codigo = fields.Char(string='Código',required=True,copy=False,readonly=True,default='Nuevo')
    nombre = fields.Char(string='Nombre del alérgeno',required=True)
    receta_id = fields.Many2one(comodel_name='gastronomia.receta',string='Receta',required=True,ondelete='restrict',help='Receta del recetario gastronómico a la que pertenece este alérgeno.')
    receta_chef = fields.Char(string='Chef',related='receta_id.chef',readonly=True)
    receta_categoria = fields.Selection(string='Categoría de la receta',related='receta_id.categoria',readonly=True)
    tipo = fields.Selection(
        selection=[
            ('cereal', 'Cereal con gluten'),
            ('crustaceo', 'Crustáceo'),
            ('huevo', 'Huevo'),
            ('pescado', 'Pescado'),
            ('mani', 'Maní / Cacahuete'),
            ('soya', 'Soya'),
            ('lacteo', 'Lácteo / Leche'),
            ('fruto_seco', 'Fruto seco'),
            ('apio', 'Apio'),
            ('mostaza', 'Mostaza'),
            ('sesamo', 'Sésamo'),
            ('sulfito', 'Sulfito'),
            ('altramuz', 'Altramuz'),
            ('molusco', 'Molusco'),
            ('otro', 'Otro'),
        ],
        string='Tipo de alérgeno',required=True,default='otro')
    severidad = fields.Selection(
        selection=[
            ('leve', 'Leve'),
            ('moderada', 'Moderada'),
            ('grave', 'Grave'),
            ('anafilaxia', 'Riesgo de anafilaxia'),
        ],string='Severidad',required=True,default='moderada')
    descripcion = fields.Text(string='Descripción')
    active = fields.Boolean(string='Activo',default=True)
    _sql_constraints = [
        (
            'codigo_unico',
            'unique(codigo)',
            'El código del alérgeno debe ser único.'
        ),
    ]

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('codigo', 'Nuevo') == 'Nuevo':
                vals['codigo'] = self.env['ir.sequence'].next_by_code('gastronomia.alergia') or 'Nuevo'
        return super().create(vals_list)
