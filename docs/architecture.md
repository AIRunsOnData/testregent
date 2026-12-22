# Architecture (planned)

Five steps on three layers. Only tests that catch a planted bug are delivered.

## Steps

1. **Study:** code, settings and existing tests.
2. **Choose:** fixed rules pick the test types.
3. **Write:** templates or AI create tests.
4. **Prove:** plant bugs and keep the useful tests. A test that catches nothing is rewritten
   once, then dropped.
5. **Deliver:** report and pull request.

## Layers

- **Core:** test planner, invented data, pipeline tests, bug planting, scoring, report.
- **Plug-ins around existing tools:** pytest, Hypothesis, dbt, DuckDB, and later others.
- **Sandbox:** all project code and tests run in Docker, with no network and no real data.

## The proof gate

A generated test is kept only if:

1. It passes on the current code three times in a row.
2. It fails on at least one planted bug, and names that bug.
3. Its expected result comes from a rule or a hand-checked value. A test that only copies
   today's output is labelled "snapshot".
4. It uses no real data, network or secrets.
5. A person approves it in a pull request.

## Rules that always hold

- Planning rules, planted bugs and pass or fail results do not use AI.
- dbt checks work with AI turned off.
- When SQL cannot be translated or run, the result is "not tested", never a guess.
