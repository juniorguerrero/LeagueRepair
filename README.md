# LeagueRepair

Offline starter for a multi-division football fixture recovery engine. The baseline checks team and venue conflicts and closed grounds. The included schedule has one intentional closure conflict.

```sh
python3 league_repair.py examples/round.json
```

Expected result: fixture F05 is flagged because North is closed in week 3. The command exits with status 1 for detected conflicts. All teams and venues are fictional.

Proposed work covers constrained schedule repair, travel and rest rules, independent exhaustive search for small cases, and a 64-team benchmark. The starter uses the Python standard library.

[MIT License](LICENSE)
