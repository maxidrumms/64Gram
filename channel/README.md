# Local Windows builds

GitHub is a source mirror only. Actions and automatic updates are disabled.
Keep credentials, generated builds, session directories and machine keys outside Git.
Run python channel/check.py --release before any deployment. Also check the
installed version independently. Do not deploy older builds or change the version
number to bypass the check. Test on a separate profile before rollout.
The package format tests use Python with zstandard 0.25.0.
