<!--
AI-NOTICE:Schema-Version=0.1
AI-NOTICE:License=BSD-3-Clause
AI-NOTICE:Project=truenas-installer
AI-NOTICE:Repository=https://github.com/pi0n00r/truenas-installer
-->

# truenas-installer

Golden Gate is an independent public fork of the TrueNAS installer source.
It is not affiliated with, endorsed by, or supported by iXsystems or the
official TrueNAS project. Upstream names identify source provenance. Any
inherited TrueNAS or iXsystems branding in the source or installer is
temporary and pending removal; it does not indicate an association with
either organization.

The Golden Gate candidate installer has not yet passed isolated boot
qualification. Its source locks and build instructions are in the
[Golden Gate build repository](https://github.com/pi0n00r/truenas-scale-build/tree/release/golden-gate-25.04.2.6-1).

## Golden Gate installation choice

The Golden Gate console installer offers **Optimize for Nextcloud** during a
fresh installation. Its default answer is **No**. Select **Yes** only when
Nextcloud ownership of shared home directories prevents OpenSSH from accepting
authorized keys under its normal StrictModes ownership checks. This choice
sets the installed SSH auxiliary option to `StrictModes no`; it does not start
the SSH service or change password authentication.

Starting the console installer with `--nextcloud` selects this option without
showing the question. The switch is not accepted with `--server` or `--doc`.

Remote installer clients can supply `"optimize_for_nextcloud": true` in the
`install` request. Omitting it or passing `false` leaves the SSH setting at the
base default. Both entry points apply the same SQL after the target database is
created. An existing nonempty SSH auxiliary setting is left intact.

NFS defaults are part of the Golden Gate middleware payload and do not depend
on this installer choice. The choice does not alter NFS configuration.

## License scope

The inherited installer keeps its upstream notices in
[debian/copyright](debian/copyright). The separately authored Nextcloud profile
in `truenas_installer/profile.py` and its test in `tests/test_profile.py` are
AGPL-3.0-or-later. Their full license text is in
[LICENSES/AGPL-3.0.txt](LICENSES/AGPL-3.0.txt); the Debian copyright file
records the file-specific exception to its inherited BSD notice.
