## Summary

- Affected record/problem IDs:
- Summary of data or tooling change:

## Verification Checklist

- [ ] Primary source(s) read directly and added to `data/sources/sources.json` with UTC `checked_date`
- [ ] Exact quantifiers, dimensions, assumptions, and baselines verified against the primary text
- [ ] AI vs. human roles attributed strictly from sourced evidence (`unknown` if unsourced)
- [ ] Append-only `history` updated for any evidence or status changes
- [ ] Disputed, challenged, or withdrawn records are NOT marked `editors_pick: true`
- [ ] Ran `python3 scripts/build.py` and `python3 scripts/build.py --check`
- [ ] Ran `python3 -m unittest discover -s tests -v`
- [ ] Conflicts of interest disclosed (if any):
