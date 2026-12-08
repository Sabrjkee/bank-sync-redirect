# Copyright 2026 Andrei Kuchuk
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl-3.0.html).

from unittest.mock import patch

from odoo.exceptions import UserError
from odoo.tests import TransactionCase


class TestAccountOnlineLinkRedirect(TransactionCase):
    def test_proxy_code_300_reopens_bank_connector(self):
        link = self.env["account.online.link"].create({})

        def redirect_response(url, data=None, ignore_status=False):
            return link._handle_response(
                {"error": {"code": 300, "data": {"mode": "reconnect"}}},
                url,
                data,
                ignore_status,
            )

        with patch.object(type(link), "_fetch_odoo_fin", side_effect=redirect_response):
            action = link.success("none", {"name": "Test Institution"})

        self.assertEqual(action["type"], "ir.actions.client")
        self.assertEqual(action["tag"], "odoo_fin_connector")
        self.assertEqual(action["params"]["mode"], "reconnect")
        self.assertEqual(link.name, "Test Institution")

    def test_ordinary_success_keeps_standard_action(self):
        link = self.env["account.online.link"].create({})

        with patch.object(type(link), "_update_connection_status", return_value={}):
            action = link.success("none", {"name": "Test Institution"})

        self.assertEqual(action, {"type": "ir.actions.client", "tag": "reload"})

    def test_unrelated_error_is_not_swallowed(self):
        link = self.env["account.online.link"].create({})

        with patch.object(
            type(link), "_update_connection_status", side_effect=UserError("Other error")
        ):
            with self.assertRaisesRegex(UserError, "Other error"):
                link.success("none", {"name": "Test Institution"})
