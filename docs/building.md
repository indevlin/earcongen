# Building it

## From the source

```sh
git clone https://github.com/indevlin/earcongen.git
cd earcongen
scripts/build.sh --deps
```

The command-line tools need nothing but numpy (`requirements.txt`); the window adds Qt
(`requirements-gui.txt`); building adds pytest, ruff and PyInstaller (`requirements-dev.txt`).

`scripts/build.sh` (Linux) and `scripts/build.ps1` (Windows) make one binary for the
computer they run on. It's put in `dist/` once it has said the right version:

| | |
|---|---|
| `EarconGen-VERSION-linux` or `-windows.exe` | the window, with `--cli` for the commands |
| `EarconGen-VERSION-PLATFORM.tar.gz` or `.zip` | the same with the licence texts, the documentation and the two command-line tools; on Linux also a menu entry and `install.sh` |
| `EarconGen-VERSION-PLATFORM.sha256` | checksums of both |

| Option | |
|---|---|
| `--deps`, `-Deps` | installs the Python packages it needs first |
| `--check`, `-Check` | runs the tests first |
| `--clean`, `-Clean` | empties `build/` and `dist/` first |
| `--no-archive`, `-NoArchive` | the binary alone |
| `--install`, `-Install` | installs it for you as well: `~/.local/bin` on Linux, `%LOCALAPPDATA%\Programs` on Windows |
| `--prefix DIR`, `-Prefix DIR` | another folder to install in |

Python is `$PYTHON`, else the active virtual environment, else `python3` on PATH.
`packaging/about.py` has what is particular to earcongen, and `packaging/earcongen.spec` what
goes in the binary. A Linux build runs where the system's C library is at least as new as on
the computer that built it.

`scripts/check_families.sh` generates every family and runs `earconcheck.py` over it: the
defects that are easy to make and impossible to hear in a diff.

## Checking a download

Beside the archives on the releases page is `EarconGen-VERSION.sha256`, with the checksum of
each. In the folder you downloaded them to:

```
sha256sum -c --ignore-missing EarconGen-VERSION.sha256
```

When there's an `EarconGen-VERSION.sha256.sig` too, it shows the list came from Indevlin. With
`signing/allowed_signers` from this repository:

```
ssh-keygen -Y verify -f signing/allowed_signers -I indevlin-vcs@indevlin.com \
    -n earcongen.release -s EarconGen-VERSION.sha256.sig < EarconGen-VERSION.sha256
```

## Releases on GitHub

`.github/workflows/release.yml` builds both when a tag named for the version, such as
`20261221`, is pushed. It checks the tag against the `version` file and that main has it, runs
the tests, builds on Ubuntu 22.04 and Windows, checks every family, and publishes a release
with that version's `## Released in VERSION` part of the changelog. If one of them fails
nothing is published. Pushing the tag again rebuilds it and replaces the files.

Only a tag on a commit that main has is built: one on a branch, or a tag main doesn't have,
stops before building. **Actions > Release > Run workflow** on the tag rebuilds it by hand.
The tests run on every push to dev, in `.github/workflows/tests.yml`.

It works with no secrets. With these, in **Settings > Secrets and variables > Actions**, it
does more:

| Secret | |
|---|---|
| `SIGNING_KEY` | signs the checksums: the private half, without a passphrase, of `signing/id_ed25519_signing.pub` |
| `DISCORD_WEBHOOK_URL` | posts a new release's part of the changelog there |

The binaries themselves aren't signed, which is why Windows asks before opening one.

## The wiki

`.github/workflows/wiki.yml` copies the README, the changelog and `docs/` to the wiki when
they change on `main`. Edit them here, not there. GitHub makes a wiki's repository when its
first page is saved, so that has to be done by hand once: **Wiki > Create the first page**.
