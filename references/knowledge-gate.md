# Knowledge demand: spec gate approvals (/bezalel:demand step 5)

Read by the command when the demand `kind` is `knowledge` and the user approves the spec.

If the kind is `knowledge`, the same OK also approves the drafts listed
under "Knowledge changes":
- each changed `prd.md` gets `approved: true` and `approved_on`, each
  changed `status.md` gets `updated` to today;
- each decision with `status: proposed` gets `status: accepted`, and a
  decision it replaces gets `status: superseded` and `superseded_by`;
- each `context.md` change listed there is applied exactly as written: the
  gap is ticked with its evidence and the item it came from is updated.
  Never change `language` or `mode`;
- `request.md` gets `state: done`. A knowledge demand ends here.
