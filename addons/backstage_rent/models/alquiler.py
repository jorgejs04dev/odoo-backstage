from odoo import api,models, fields #api trae los decoradores: le dicen a odoo cuando ejecutar un método

class Alquiler(models.Model):
    _name = 'backstage.alquiler'        #Odoo  crea en PostgreSQL la tabla backstage_alquiler 
    _description = 'Alquiler de equipo'
    _rec_name = 'equipo_id'

    equipo_id = fields.Many2one('backstage.equipo', string='Equipo', required=True) #IMPORTANTE: Un equipo puede tener muchos alquileres 
    cliente_id = fields.Many2one('res.partner', string='Cliente', required=True)    #IMPORTANTE: Un cliente puede tener muchos alquileres
    fecha_inicio = fields.Date(string='Desde', required=True,                       
                               default=fields.Date.context_today)
    fecha_fin = fields.Date(string='Hasta', required=True)
    estado = fields.Selection([
        ('presupuesto', 'Presupuesto'),
        ('en_curso', 'En curso'),
        ('devuelto', 'Devuelto'),
    ], string='Estado', default='presupuesto')

# ---- Clase 4: cálculos ----
    precio_dia = fields.Float(related='equipo_id.precio_dia', string='Precio por día') #related:un cambio relacionado. Muestra en el alquiler el precio del equipo, entrando por el Many2one equipo_id
    #Así, si cambió el precio del equipo, se actualiza automáticamente en el alquiler.
    dias = fields.Integer(string='Días', compute='_compute_total', store=True) 
    #compute: Indica que es un campo calculado. (su valor no lo indica nadie a mano, se calcula con un metodo)
    total = fields.Float(string='Total (€)', compute='_compute_total', store=True)
    tipo_cliente = fields.Selection(related='cliente_id.tipo_cliente', string='Tipo de cliente', store=True)

    @api.depends('fecha_inicio', 'fecha_fin', 'equipo_id.precio_dia')
    def _compute_total(self):
        for alquiler in self:
            if alquiler.fecha_inicio and alquiler.fecha_fin:
                alquiler.dias = (alquiler.fecha_fin - alquiler.fecha_inicio).days + 1
            else:
                alquiler.dias = 0
            alquiler.total = alquiler.dias * alquiler.equipo_id.precio_dia
    #Este método (_compute_total) sólo se ejcuta cuando existe una fecha de inicio y de fin y un precio por dia.