# Proposals

The record of every change to the method. A proposal names the files and the
exact text to change, the evidence, the expected effect and the drift risk.
The maintainer merges or declines; on merge, `METHOD_VERSION` in
`observatory/__init__.py` is bumped and scorecards before and after are no
longer comparable. Agents propose here and never apply changes themselves
(see the `instrument-review` skill).
