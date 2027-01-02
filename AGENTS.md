<!-- devloop-tools:start semble=0.9.2 chunkhound=7.0.0 -->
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

### ChunkHound: how do these parts work together?

```sh
chunkhound index .                                             # first: bring the index up to date
chunkhound research --path-filter SOURCE/ "How does a job get from waiting to done?" .
chunkhound search "points limit" . --commit-range origin/main..HEAD   # only what this branch changed
```

semble comes first. Then one question, never for a single lookup, and not in a small repository: there semble
and reading are faster.

- A developer: when the task has a `MAP` line, or when the parts it joins are too much to read in a few minutes.
- A reviewer or a filter: when you cannot see from the change which other parts depend on it. Ask about the
  code, never about how the change came about.

`SOURCE/` is the folder that holds the code: without it, old documents and task records push the code
itself out of the answer. Then read the places it names.

It sends code to the model providers set on this machine and costs money. When `index` reports errors, the
index has gaps, and "not found" proves nothing. A later run neither fills nor mentions them: only
`chunkhound index . --force-reindex` does.

`research` can take two minutes or more, which is longer than a shell call waits by itself. Start it once and wait:

- Claude Code: give the call of the Bash tool the longest `timeout` that the tool allows.
- Codex: `exec_command` returns a `session_id` while the command still runs. Call `write_stdin` with that id and
  empty `chars`, again and again, until it reports an exit code.
<!-- devloop-tools:end -->
