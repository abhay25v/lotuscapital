# Faulty Spec Analysis

## Spec 1 — RiskManager

Missing:
- Definition of "optimal_kelly_fraction"
- No mathematical formula

Why unimplementable:
There is no deterministic computation path.

Questions:
- What is the explicit formula?
- What inputs does it require?

---

## Spec 2 — PortfolioBuilder

Missing:
- What does "best judgment" mean?
- No optimization or rule system

Why unimplementable:
Human judgment cannot be compiled.

Questions:
- What algorithm selects allocations?
- What constraints exist?

---

## Spec 3 — ExecutionEngine

Missing:
- Definition of "favorable"
- Definition of "minimize"

Why unimplementable:
No thresholds or formulas exist.

Questions:
- What market indicators define favorable?
- What is the slippage model?
