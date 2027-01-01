<!-- devloop-tools:start semble=0.9.2 -->
## Finding code

Written by cao-devloop-kit (`bin/devloop agent_tools write`). Do not edit this section: change the kit's
settings. Notes of your own go outside it.

Each tool has one job. For an exact name, or for every place a string occurs, `rg` or `grep` is still
the right one. What a tool returns is a hint: read the file before you rely on it. If a command is
missing or fails, go on without it; do not install or repair it.

### semble: is there something like this already?

```sh
semble search "retry a failed job" . --max-snippet-lines 10    # also: --content docs, config or all
semble find-related FILE LINE .                                # code that resembles that line
```

- Writing code: once for each function or check you are about to add, before you write it. Use what
  is there, or share it.
- Reviewing: once for each function or check the change adds. Code that does the same a second time,
  or another place that needed the same change, is a finding.

It runs on this machine in a second or two and follows the files by itself. Go straight to the file
and line it names; do not search for the same thing a second time.
<!-- devloop-tools:end -->
