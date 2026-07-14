from odoo import api, fields, models
from odoo.exceptions import ValidationError


class GastronomiaIngrediente(models.Model):
    _name = 'gastronomia.ingrediente'
    _description = 'Ingrediente Gastronómico'
    _order = 'codigo asc'

    codigo = fields.Char(string='Código',required=True,copy=False,readonly=True,default='Nuevo')
    nombre = fields.Char(string='Nombre del ingrediente',required=True)
    receta_id = fields.Many2one(comodel_name='gastronomia.receta',string='Receta',required=True,ondelete='restrict',help='Receta del recetario gastronómico a la que pertenece este ingrediente.')
    receta_chef = fields.Char(string='Chef',related='receta_id.chef',readonly=True)
    receta_categoria = fields.Selection(string='Categoría de la receta',related='receta_id.categoria',readonly=True)
    cantidad = fields.Float(string='Cantidad',required=True,digits=(16, 3),default=1.0)
    unidad = fields.Selection(
        selection=[
            ('g', 'Gramos (g)'),
            ('kg', 'Kilogramos (kg)'),
            ('ml', 'Mililitros (ml)'),
            ('l', 'Litros (l)'),
            ('taza', 'Taza'),
            ('cda', 'Cucharada'),
            ('cdita', 'Cucharadita'),
            ('unidad', 'Unidad'),
            ('pizca', 'Pizca'),
            ('al_gusto', 'Al gusto'),
        ],string='Unidad de medida',required=True,default='g')
    tipo = fields.Selection(
        selection=[
            ('proteina', 'Proteína'),
            ('vegetal', 'Vegetal'),
            ('fruta', 'Fruta'),
            ('lacteo', 'Lácteo'),
            ('cereal', 'Cereal / Harina'),
            ('condimento', 'Condimento / Especia'),
            ('grasa', 'Grasa / Aceite'),
            ('liquido', 'Líquido'),
            ('otro', 'Otro'),
        ],string='Tipo de ingrediente',required=True,default='otro')
    opcional = fields.Boolean(string='Opcional',default=False,help='Indica si el ingrediente es opcional en la receta.')
    observaciones = fields.Char(string='Observaciones',help='Ej: finamente picado, a temperatura ambiente, sin semillas.')
    active = fields.Boolean(string='Activo',default=True)
    _sql_constraints = [
        (
            'codigo_unico',
            'unique(codigo)',
            'El código del ingrediente debe ser único.'
        ),
    ]

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('codigo', 'Nuevo') == 'Nuevo':
                vals['codigo'] = self.env['ir.sequence'].next_by_code('gastronomia.ingrediente') or 'Nuevo'
        return super().create(vals_list)

    @api.constrains('cantidad')
    def _check_cantidad(self):
        for record in self:
            if record.cantidad <= 0:
                raise ValidationError('La cantidad debe ser mayor a cero.')
