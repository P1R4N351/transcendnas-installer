# AI-NOTICE:Schema-Version=0.1
# AI-NOTICE:Copyright-Holder=Transcend Spectrum Inc.
# AI-NOTICE:License=AGPL-3.0-or-later
# AI-NOTICE:Project=truenas-installer
# AI-NOTICE:Repository=https://github.com/pi0n00r/truenas-installer

import sqlite3

from truenas_installer.profile import installation_sql


def test_nextcloud_profile_changes_only_empty_ssh_options():
    db = sqlite3.connect(':memory:')
    db.executescript('''
        CREATE TABLE services_ssh (id INTEGER PRIMARY KEY, ssh_options TEXT NOT NULL);
        CREATE TABLE system_keyvalue (id INTEGER PRIMARY KEY, key TEXT UNIQUE, value TEXT NOT NULL);
        CREATE TABLE services_nfs (id INTEGER PRIMARY KEY, allow_nonroot INTEGER NOT NULL);
        INSERT INTO services_ssh VALUES (1, '');
        INSERT INTO services_nfs VALUES (1, 1);
    ''')
    assert installation_sql('', optimize_for_nextcloud=False) == ''
    db.executescript(installation_sql('', optimize_for_nextcloud=False))
    assert db.execute('SELECT ssh_options FROM services_ssh').fetchone()[0] == ''

    db.executescript(installation_sql('', optimize_for_nextcloud=True))
    assert db.execute('SELECT ssh_options FROM services_ssh').fetchone()[0] == 'StrictModes no'
    assert db.execute("SELECT value FROM system_keyvalue WHERE key = 'genasis:nextcloud_profile'").fetchone()[0] == 'true'
    assert db.execute('SELECT allow_nonroot FROM services_nfs').fetchone()[0] == 1

    db.execute("UPDATE services_ssh SET ssh_options = 'AllowUsers test'")
    db.executescript(installation_sql('SELECT 1;', optimize_for_nextcloud=True))
    assert db.execute('SELECT ssh_options FROM services_ssh').fetchone()[0] == 'AllowUsers test'
