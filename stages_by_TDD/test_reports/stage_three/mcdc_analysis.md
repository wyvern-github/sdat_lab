# Stage Three - MC/DC analysis

Run: 2026-11-26 23:55:34 CET (revision 4dcbd9a (working tree has uncommitted changes))

Every `and` / `or` expression of the stage source files is instrumented while the tests run. For each condition the report lists an independence pair: two evaluations in which only that condition (among the evaluated ones) differs and the decision outcome flips (masking MC/DC; short-circuited conditions are marked `-`).

**MC/DC coverage: 100.0% (0/0 conditions)**

The source files contain no multi-condition decisions.
