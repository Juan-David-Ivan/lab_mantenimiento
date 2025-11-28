# -*- coding: utf-8 -*-
# from odoo import http


# class LabMantenimiento(http.Controller):
#     @http.route('/lab_mantenimiento/lab_mantenimiento', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/lab_mantenimiento/lab_mantenimiento/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('lab_mantenimiento.listing', {
#             'root': '/lab_mantenimiento/lab_mantenimiento',
#             'objects': http.request.env['lab_mantenimiento.lab_mantenimiento'].search([]),
#         })

#     @http.route('/lab_mantenimiento/lab_mantenimiento/objects/<model("lab_mantenimiento.lab_mantenimiento"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('lab_mantenimiento.object', {
#             'object': obj
#         })

