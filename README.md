# innersource-scorecard

> Inner-source health scorecard — grades repos on discoverability, documentation, contribution friction, and adoption.

![CI](https://github.com/brianpelow/innersource-scorecard/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.12+-green.svg)

## Overview

`innersource-scorecard` grades any GitHub repository against a
comprehensive inner-source health rubric covering discoverability,
documentation quality, contribution friction, and adoption signals.
It generates a letter grade and a list of fixes, all from fixed rules.

Built for platform engineering teams in regulated financial services
and manufacturing who want to systematically improve the reusability
and quality of internal shared services.

## Scorecard dimensions

| Dimension | Weight | Checks |
|-----------|--------|--------|
| Discoverability | 25% | README, license and metadata files |
| Documentation | 30% | ADRs, CONTRIBUTING, CHANGELOG, API docs |
| Contribution friction | 25% | PR templates, CI, issue templates, CODEOWNERS |
| Adoption signals | 20% | Recent commits, tests, container support, scheduled workflow, stars when supplied |

## Quick start

```bash
pip install git+https://github.com/brianpelow/innersource-scorecard

innersource-scorecard score brianpelow/repoforge
innersource-scorecard score ./my-service --json
innersource-scorecard batch ./repos --limit 10
```

`score` takes a local folder, or `owner/name` to clone a public GitHub repository. If neither works it exits with an error and scores nothing. `batch` takes a local folder that holds repositories.

## Grades

| Grade | Score | Meaning |
|-------|-------|---------|
| A | 90-100 | Exemplary inner-source health |
| B | 75-89 | Good, minor improvements needed |
| C | 60-74 | Adequate, notable gaps |
| D | 45-59 | Poor, significant work required |
| F | 0-44 | Failing inner-source standards |

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Apache 2.0