from odoo import api, fields, models
from odoo.exceptions import ValidationError


class GastronomiaReceta(models.Model):
    _name = 'gastronomia.receta'
    _description = 'Receta Gastronómica'
    _order = 'codigo asc, nombre asc'

    codigo = fields.Char(string='Código',required=True,copy=False,readonly=True,default='Nuevo')
    nombre = fields.Char(string='Nombre de la receta',required=True)
    chef = fields.Char(string='Chef responsable',required=True)
    categoria = fields.Selection(
        selection=[
            ('entrada', 'Entrada'),
            ('sopa', 'Sopa / Crema'),
            ('plato_principal', 'Plato principal'),
            ('ensalada', 'Ensalada'),
            ('postre', 'Postre'),
            ('bebida', 'Bebida'),
            ('snack', 'Snack / Aperitivo'),
            ('otro', 'Otro'),
        ],string='Categoría',required=True,default='plato_principal')
    dificultad = fields.Selection(
        selection=[
            ('facil', 'Fácil'),
            ('intermedio', 'Intermedio'),
            ('avanzado', 'Avanzado'),
            ('experto', 'Experto'),
        ],string='Dificultad',required=True,default='facil')
    tiempo_prep = fields.Integer(string='Tiempo de preparación (min)',)
    tiempo_coccion = fields.Integer(string='Tiempo de cocción (min)',)
    porciones = fields.Integer(string='Número de porciones',default=1)
    costo = fields.Float(string='Costo estimado (USD)',digits=(16, 2))
    calorias = fields.Integer(string='Calorías (kcal)')
    origen = fields.Char(string='País / Región de origen')
    ingredientes = fields.Text(string='Ingredientes')
    preparacion = fields.Text(string='Preparación paso a paso')
    imagen = fields.Binary(string='Foto de la receta')
    estado = fields.Selection(
        selection=[
            ('borrador', 'Borrador'),
            ('disponible', 'Disponible'),
            ('temporada', 'De temporada'),
            ('descontinuada', 'Descontinuada'),
        ],string='Estado',required=True,default='borrador')
    active = fields.Boolean(string='Activo',default=True)
    _sql_constraints = [
        (
            'codigo_unico',
            'unique(codigo)',
            'El código de la receta debe ser único.'
        ),
    ]

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('codigo', 'Nuevo') == 'Nuevo':
                vals['codigo'] = self.env['ir.sequence'].next_by_code('gastronomia.receta') or 'Nuevo'
        return super().create(vals_list)

    @api.constrains('tiempo_prep')
    def _check_tiempo_prep(self):
        for record in self:
            if record.tiempo_prep and record.tiempo_prep < 0:
                raise ValidationError('El tiempo de preparación no puede ser negativo.')

    @api.constrains('tiempo_coccion')
    def _check_tiempo_coccion(self):
        for record in self:
            if record.tiempo_coccion and record.tiempo_coccion < 0:
                raise ValidationError('El tiempo de cocción no puede ser negativo.')

    @api.constrains('costo')
    def _check_costo(self):
        for record in self:
            if record.costo < 0:
                raise ValidationError('El costo estimado no puede ser menor que cero.')

    @api.constrains('porciones')
    def _check_porciones(self):
        for record in self:
            if record.porciones and record.porciones <= 0:
                raise ValidationError('El número de porciones debe ser mayor a cero.')
