# LLM Engineer Technical Assessment

## Overview
This submission implements a deterministic, specification-driven scoring engine and guardrail system following the "compiler, not designer" principle.

## Approach

**Part 1: Logic Specification Translation (60 points)**
- Translates YAML logic specification into executable Python without interpretation
- Implements exact mathematical formulas (z-score normalization, confidence adjustment)
- Handles edge cases (zero standard deviation, empty sectors, invalid inputs)
- Includes comprehensive unit tests for normal and edge cases

**Part 2: Guardrail Implementation (20 points)**
- Enforces guardrails preventing logic drift, randomness, or unauthorized behavior
- Static analysis detects forbidden patterns (random operations, external API calls)
- Runtime validation ensures input/output schema compliance
- Tests demonstrate detection of violations

**Part 3: Error Detection (20 points)**
- Documents why ambiguous logic specifications must be rejected before implementation
- Identifies missing formulas, undefined terms, and non-deterministic directives
- Provides specific questions for Logic Designer to resolve ambiguities

## Key Principle
All implementations act as a compiler: translating specifications deterministically without adding features, making assumptions, or enhancing logic.

