# Changelog

## [Unreleased]

## 2026-12-30

### Fixed
- **`score owner/repo` scored the wrong repository.** It read the current directory and labelled it with the requested name.
- Activity was not read from git history.

### Added
- First architecture decision record: score the repository that was asked for.
- Security policy.

### Security
- GitHub Actions are pinned to commit hashes, and workflows run with read-only tokens unless a job needs more.
- The dependency lock file is committed, checked in CI and refreshed.

## [0.1.0] - 2026-04-12

### Added
- Discoverability checks (README, description, topics, license)
- Documentation checks (ADRs, CONTRIBUTING, CHANGELOG, API docs)
- Contribution friction checks (PR templates, CI, issue templates)
- Adoption checks (stars, forks, external contributors)
- Composite scorecard with letter grade
- AI-generated improvement recommendations
- Nightly self-scorecard agent workflow