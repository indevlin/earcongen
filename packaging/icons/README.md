# Icons

The build looks for one file here and carries on without it:

| File | Used by |
|---|---|
| `earcongen.ico` | the Windows executable |

It isn't committed. A build with no icons is correct — it just gets the
platform's default — so a fork can produce working binaries without
supplying artwork.

Six candidate marks are in `candidates/`, with notes on what each one
says and where each is weak, plus the commands for turning the winner
into that file.

Linux binaries take no icon at build time; a desktop entry supplies one.

If you add it, 256×256 is enough for the `.ico`.
