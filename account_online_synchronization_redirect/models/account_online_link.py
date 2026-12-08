# Copyright 2026 Andrei Kuchuk
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl-3.0.html).

from odoo import models
from odoo.addons.account_online_synchronization.models.account_online import (
    OdooFinRedirectException,
)


class AccountOnlineLink(models.Model):
    _inherit = "account.online.link"

    def success(self, mode, data):
        try:
            return super().success(mode, data)
        except OdooFinRedirectException as redirect:
            return self._handle_odoofin_redirect_exception(mode=redirect.mode)
