# ADR 0001: Score the repository that was asked for

**Status:** Accepted
**Date:** 2026-12-30

## Context

`score owner/repo` ran the checks on the current directory and printed the result under the requested name.

## Decision

1. A remote name is cloned and scored, or the command fails.
2. A path is scored in place.
3. Activity is read from git history.

## Consequences

Scoring a remote repository takes as long as a shallow clone.
