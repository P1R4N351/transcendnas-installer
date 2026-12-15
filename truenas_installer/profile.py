# AI-NOTICE:Schema-Version=0.1
# AI-NOTICE:Copyright-Holder=Transcend Spectrum Inc.
# AI-NOTICE:License=AGPL-3.0-or-later
# AI-NOTICE:Project=truenas-installer
# AI-NOTICE:Repository=https://github.com/pi0n00r/truenas-installer

"""Explicit fresh-install profile settings shared by console and RPC installs."""


def installation_sql(serial_sql: str, *, optimize_for_nextcloud: bool = False) -> str:
    if not optimize_for_nextcloud:
        return serial_sql

    # A fresh installation starts with no SSH auxiliary options. Do not replace
    # options restored from a pre-existing configuration database.
    nextcloud_sql = (
        "UPDATE services_ssh SET ssh_options = 'StrictModes no' "
        "WHERE id = 1 AND trim(ssh_options) = '';"
    )
    profile_sql = (
        "INSERT OR IGNORE INTO system_keyvalue (key, value) "
        "VALUES ('genasis:nextcloud_profile', 'true');"
    )
    return '\n'.join(part for part in (serial_sql, nextcloud_sql, profile_sql) if part)
