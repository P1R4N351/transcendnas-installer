<!--
AI-NOTICE:Schema-Version=0.1
AI-NOTICE:Copyright-Holder=Transcend Spectrum Inc.
AI-NOTICE:License=BSD-3-Clause
AI-NOTICE:Project=truenas-installer
AI-NOTICE:Repository=https://github.com/pi0n00r/truenas-installer
-->

# truenas-installer

Debian Installer for TrueNAS

## Golden Gate installation choice

The Golden Gate console installer offers **Optimize for Nextcloud** during a
fresh installation. Its default answer is **No**. Select **Yes** only when
Nextcloud ownership of shared home directories prevents OpenSSH from accepting
authorized keys under its normal StrictModes ownership checks. This choice
sets the installed SSH auxiliary option to `StrictModes no`; it does not start
the SSH service or change password authentication. It also records the opt-in
profile so local pull rsync tasks targeting an exact NFSv4 dataset root can
change that dataset from `aclmode=RESTRICTED` to `PASSTHROUGH` before syncing.
This keeps named ACL entries while allowing rsync to set required mode bits.
Other datasets and push tasks are unaffected.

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
