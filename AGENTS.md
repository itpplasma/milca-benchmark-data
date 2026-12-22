# Rules for agents

[CONTRIBUTING.md](CONTRIBUTING.md) is binding. In addition:

- Establish the origin of a file from its source, not from its name, its licence
  header or a statement in another file. Record it in `MANIFEST.tsv` before
  staging the file.
- Stop and ask the maintainer when the origin or licence is unknown, when a file
  comes from a private repository, a mail, a shared folder or a device
  database, or when a rule seems not to fit.
- Never copy data here from a private repository or a cluster directory without
  tracing it to a public input.
- Never weaken `scripts/check.py`, add a licence to its list or bypass it to get a
  file in. Only a person changes these rules.
- Run `python3 scripts/check.py` before every commit and stage explicit paths.
- Never change the visibility of the repository or rewrite its history without an
  explicit request.
- Do not regenerate a reference to make a MILCA test pass. State the reason for
  every changed reference in the pull request.
