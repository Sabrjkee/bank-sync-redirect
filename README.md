# Bank synchronization redirect for Odoo 20

An independent Odoo 20 Enterprise add-on by Andrei Kuchuk.

After a user completes bank consent, Odoo Fin can respond to the connection
status check with redirect code `300`. In affected Odoo 20 Enterprise releases,
`account.online.link.success()` lets the resulting
`OdooFinRedirectException` escape to the web client as an `RPC_ERROR`.

This add-on inherits `account.online.link`, preserves Odoo's normal `success()`
behavior, and passes only that redirect exception to Odoo's existing redirect
handler. The bank connector then opens in the mode requested by Odoo Fin.
It does not contain institution-specific rules, credentials, or copied Odoo
Enterprise source code.

## Requirements

- Odoo 20 Enterprise with a valid subscription
- The Enterprise `account_online_synchronization` module
- An Odoo deployment that permits custom add-ons

The add-on follows the Odoo 20 Enterprise error path documented in
[odoo/odoo#290580](https://github.com/odoo/odoo/issues/290580).
Its Odoo 20 runtime tests have not yet been run. Verify the behavior against
your exact Odoo 20 release before deploying. It is not applicable to Odoo
Community installations without the Enterprise bank synchronization module.

## Install

Add this repository to the Odoo add-ons path, update the Apps list, then install
`account_online_synchronization_redirect`. For a managed deployment, install
only this add-on in the intended database with `-i
account_online_synchronization_redirect` and restart Odoo according to that
deployment's release procedure.

No configuration, new model, data migration, or scheduled job is required.
The add-on does not resolve provider-side consent failures; it handles the
redirect response when the provider asks Odoo to continue authorization.

## Background

The same upstream failure path is described in
[odoo/odoo#290580](https://github.com/odoo/odoo/issues/290580).
This add-on is a temporary workaround for installations that cannot wait for
an upstream Enterprise fix. Check whether a newer Odoo release already handles
the redirect before installing or upgrading this add-on.

## Tests

The add-on includes Odoo `TransactionCase` tests for redirect code `300`,
ordinary success, and unrelated errors. Run them on an isolated Odoo 20
Enterprise test database with `--test-enable --test-tags
/account_online_synchronization_redirect`.

## License

LGPL-3.0-or-later. See [LICENSE](LICENSE).

## Version branches

| Branch | Verification |
| --- | --- |
| [18.0](https://github.com/Sabrjkee/bank-sync-redirect/tree/18.0) | Installation, upgrade, and three tests passed on `18.0+e-20260804`. |
| [19.0](https://github.com/Sabrjkee/bank-sync-redirect/tree/19.0) | Installation, upgrade, and three tests passed on `19.0-20261203` with a local Enterprise add-on snapshot. |
| [20.0](https://github.com/Sabrjkee/bank-sync-redirect/tree/20.0) | Based on the Odoo 20 traceback and source analysis in the upstream issue; runtime tests pending. |
