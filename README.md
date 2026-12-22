# TestRegent™

**The testing suite that proves its own tests.** By [AI Runs on Data™](https://airunsondata.com).

TestRegent answers one question for a team: would our tests notice if this code went wrong?
It studies a project, chooses the tests it needs, writes them, and keeps a test only if it
catches a planted bug. Approved tests then stay in CI/CD.

> **Status: planning (v0.0.1).** The repository structure is in place; the product is being built.
> Nothing below is released yet.

## Planned

1. **Study:** finds the languages, frameworks, models and existing tests in a project.
2. **Choose:** fixed rules pick the kinds of test the project needs.
3. **Write:** templates, or AI for Python, write the tests.
4. **Prove:** small bugs are planted; a test is kept only if it catches one and names it.
5. **Deliver:** an HTML report and, later, a pull request with the proof.

AI never decides whether a test passes.

## Pipeline checks that need no expected answer

- Running twice gives the same result as running once.
- Late data ends with the same total as on-time data.
- A correction reaches every table that uses it.
- A crash and restart matches a clean run.
- A renamed or missing column fails clearly.

## Planned commands (release 1: dbt, SQL and Python)

```bash
testregent scan      # study the project
testregent plan      # choose the tests
testregent write     # write the tests
testregent prove     # plant bugs and keep only tests that catch them
testregent report    # write the HTML report
```

## Layout

| Path | Purpose |
|---|---|
| `src/testregent/` | study, plan, data, write, prove, run, plugins, report and CLI |
| `tests/selftest/` | A good and a bad example for every check |
| `benchmarks/` | Public projects, planted bugs and published results |
| `docs/` | [Architecture](docs/architecture.md) and design records |

## Licence

Apache 2.0. See [LICENSE](LICENSE).

TestRegent™ and AI Runs on Data™ are trademarks of Rakesh Chaudhary.
