# oeis-a297444-proof

Proof of the base-3 down-variation minimizer conjecture in [OEIS A297444](https://oeis.org/A297444).

## Result

A297444 is defined by

```text
a(0)=1, a(1)=3, a(2)=6, a(3)=33,
a(n)=a(n-1)+9a(n-2)-9a(n-3)  for n>=4.
```

The entry conjectures that `a(n)` is the least positive integer whose base-3 down-variation is exactly `n`.

This repository contains a proof. The least witnesses are precisely the alternating base-3 words

```text
(20)^k       for down-variation 2k,
10(20)^k     for down-variation 2k+1,
```

and these values agree with the recurrence. In closed form,

```text
a(2k)   = 3(9^k - 1)/4,
a(2k+1) = (15*9^k - 3)/4.
```

`PROOF.md` contains the full mathematical proof, including the digit-length capacity bound, exact finite-horizon Bellman lemma, tight-word alternation argument, reproduction commands, and status audit.

## Finite verification

The universal proof does not depend on computation. `verify_A297444.py` independently checks the recurrence values, digit patterns, down-variations, exact finite-horizon capacity formula, and exhaustive first occurrences through down-variation 14.

```sh
python3 verify_A297444.py
```

Expected final output:

```text
PASS: recurrence/digit/down-variation checks for 0<=n<=40
PASS: exact brute-force capacity formula checks for 0<=t<=8
PASS: exhaustive first-occurrence scan of all positive integers <= 3587226 for 0<=n<=14
```

The script was rerun independently in the integrating parent session and passed.

## Status audit

As of November 27, 2026, the public OEIS entry still labels the minimizer statement as a conjecture and does not attach a proof comment. A focused web search found no prior independent proof. This is a rigorous conventional mathematical proof, not yet a Lean formalization.

No OEIS editors or other external people have been contacted from this repository.
