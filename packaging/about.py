"""What scripts/build.py builds."""

NAME = "EarconGen"
COMMAND = "EarconGen"
ID = "net.indevlin.earcongen"
SUMMARY = "Families of notification sounds"
CATEGORIES = "AudioVideo;Audio;"
OPENS = ""
ICON = ""
SPEC = "packaging/earcongen.spec"
#: Never imports Qt, so it needs no display.
VERSION_ARGS = ["--cli", "version"]
REQUIRES = ["-r", "requirements-dev.txt"]
MODULES = ["numpy", "PySide6"]
#: The command-line tools ship as source, beside the licence texts that
#: LGPLv3 4(b) requires.
INCLUDE = ["LICENSE", "THIRD-PARTY-NOTICES.md", "README.md", "USAGE.md",
           "CHANGELOG.md", "earcongen.py", "earconcheck.py", "licenses"]


def check() -> str:
    """What else stops a build, if anything."""
    return ""
