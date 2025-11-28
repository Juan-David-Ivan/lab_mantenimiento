# -*- coding: utf-8 -*-

from odoo import models, fields, api

class incidencia(models.Model):
    _name = 'lab_mantenimiento.incidencia'
    _description = 'Incidencia que se notifica en el laboratorio'
    _rec_name = 'nombreIncidencia'

    # Atributos
    nombreIncidencia = fields.Char(string='Nombre de la incidencia')
    estadoIncidencia = fields.Selection([
        ('nueva', 'Nueva'),
        ('pendiente', 'Pendiente'),
        ('cancelada', 'Cancelada'),
        ('solucionada', 'Solucionada')
    ], string='Estado', default='pendiente')
    tipoIncidencia = fields.Selection([
        ('equipos','Hardware'),
        ('programa','Software')
    ], string = 'Tipo', default='programa')




    # Relacion entre tablas
    equipo_id = fields.Many2one('lab_equipos.equipo', string="Equipo asociado a la incidencia")
    software_id = fields.Many2one('lab_equipos', string="Software asociado a la incidencia", required=True)
    tecnico_id = fields.Many2one('lab_mantenimiento.tecnico', string='Tecnico')


class tecnico(models.Model):
    _name = 'lab_mantenimiento.tecnico'
    _description = 'Técnico que controla las incidencias'
    _rec_name = 'nombreTecnico'

    # Atributos
    nombreTecnico = fields.Char(string='Nombre del técnico')
    tipoTecnico = fields.Selection([
        ('equipos','Hardware'),
        ('programa','Software')
    ], string = 'Tipo de técnico', default='programa')

    # Relacion entre tablas
    incidencias_ids = fields.One2many('lab_mantenimiento.incidencia','tecnico_id',string='Incidencias')


# class lab_mantenimiento(models.Model):
#     _name = 'lab_mantenimiento.lab_mantenimiento'
#     _description = 'lab_mantenimiento.lab_mantenimiento'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

