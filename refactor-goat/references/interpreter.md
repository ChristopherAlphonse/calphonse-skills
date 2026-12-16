# Interpreter

**Category:** Behavioral

**Intent:** Represent a small grammar as a set of expression types and interpret sentences in that grammar.

## Use when
- The domain has a small, stable language of expressions or rules.
- Expressions can be composed recursively and evaluated consistently.
- The grammar is simple enough that one representation per rule remains understandable.

## Detect
- Rules repeatedly parse or evaluate the same domain-specific expression structure.
- An expression hierarchy or abstract syntax tree represents grammar productions, and each expression knows how to interpret itself in a context.

## Do not use when
- The grammar is large, evolving, ambiguous, or needs robust parsing diagnostics.
- A parser generator, established parser library, evaluator, or ordinary conditional is more suitable.
- The proposed expression classes merely wrap simple boolean conditions.

## Structure
- **Abstract expression:** common interpretation contract.
- **Terminal expressions:** represent basic grammar elements.
- **Nonterminal expressions:** compose other expressions according to grammar rules.
- **Context:** supplies values or state required during interpretation.
- **Client/parser:** builds the expression structure from input.

## Trade-offs and checks
- Keep grammar scope explicit and validate input before evaluation.
- Avoid unsafe evaluation of user-provided code or expressions.
- Define precedence, associativity, errors, resource limits, and recursion depth where relevant.
- Add grammar tests for valid, invalid, nested, and boundary expressions.

## Distinguish from
A parser constructs or validates syntax; an interpreter evaluates its meaning. Many systems need both. Do not hand-roll a general-purpose language implementation under the label Interpreter.
