---
name: test-driven-development
description: Use when implementing any feature or bugfix, before writing implementation code
---

# Test-Driven Development (TDD)

## Overview

Write the test first. Watch it fail. Write minimal code to pass.

**Core principle:** If you didn't watch the test fail, you don't know if it tests the right thing.

**Violating the letter of the rules is violating the spirit of the rules.**

## When to Use

**Always:**
- New features
- Bug fixes
- Refactoring
- Behavior changes

**Exceptions (ask your human partner):**
- Throwaway prototypes
- Generated code
- Configuration files

Thinking "skip TDD just this once"? Stop. That's rationalization.

## The Iron Law

```
NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST
```

Write code before the test? Delete it. Start over.

**No exceptions:**
- Don't keep it as "reference"
- Don't "adapt" it while writing tests
- Don't look at it
- Delete means delete

Implement fresh from tests. Period.

## Red-Green-Refactor

**RED:** Write a failing test that defines the desired behavior. The test must fail for the right reason (not a compile error or setup bug).

**GREEN:** Write the minimal implementation code to make the test pass. Do not add anything beyond what the test requires.

**Refactor:** Clean up the implementation while keeping all tests passing. Extract helpers, rename for clarity, remove duplication. Every refactor step must keep the suite green.

## The Discipline

- Write ONE test at a time. One assertion cluster per test.
- Watch the test fail FIRST. A test that passes on first write is not testing what you think.
- Write ONLY enough code to make that one test pass.
- Run the FULL suite after every change, not just the new test.
- Refactor only when all tests are green.
- Never skip the failing-test step - it is the proof that your test can detect a real failure.

## When NOT to Use

- Throwaway prototypes (ask your human partner first)
- Generated code
- Configuration files

## Verification Checklist

- [ ] Test written BEFORE implementation code
- [ ] Test run and confirmed FAILING before implementation
- [ ] Minimal code written to make test pass
- [ ] Full test suite run after every change
- [ ] All tests green after refactor
- [ ] No production code without a failing test first
