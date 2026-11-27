# OEIS A297444: proof of the base-3 down-variation conjecture

## Result

**Theorem.** Let \(a(n)\) be OEIS A297444, defined by
\[
a(0)=1,\quad a(1)=3,\quad a(2)=6,\quad a(3)=33,\quad
 a(n)=a(n-1)+9a(n-2)-9a(n-3)\quad(n\ge4).
\]
For every \(n\ge0\), \(a(n)\) is the least positive integer whose base-3 down-variation is exactly \(n\).

Here, for base-3 digits \(x_1x_2\cdots x_L\), read from most significant to least significant, the down-variation is
\[
D(x_1\cdots x_L)=\sum_{i=1}^{L-1}\max(x_i-x_{i+1},0).
\]
This is the definition implemented in the Mathematica program in OEIS A297441.

Thus the `%C` statement in A297444, “Conjecture: \(a(n)\) = least positive whose base-3 down-variation is \(n\),” is true.

## Proof

### 1. Digit-length capacity

For a word of \(L\) base-3 digits there are \(L-1\) adjacent transitions. Group the transitions as
\[
(x_1,x_2,x_3),\quad (x_3,x_4,x_5),\quad\ldots
\]
In every triple \(a,b,c\in\{0,1,2\}\),
\[
\max(a-b,0)+\max(b-c,0)\le2,
\]
because a drop beginning at \(a\) followed by a drop beginning at \(b\) cannot have total size more than the largest digit value \(2\). A possible final unpaired transition also has size at most \(2\). If \(T=L-1\) is the number of transitions, this pairing gives the bound
\[
2\left\lfloor\frac T2\right\rfloor+2(T\bmod 2)
   =2\left\lfloor\frac L2\right\rfloor.
\]
Consequently
\[
D(x_1\cdots x_L)\le2\left\lfloor\frac L2\right\rfloor. \tag{1}
\]

Now fix \(n>0\) and put
\[
\ell_n=2\left\lceil \frac n2\right\rceil.
\]
If \(D(w)=n\), then (1) forces the length \(L\) of \(w\) to satisfy \(L\ge\ell_n\). Moreover every integer with more than \(\ell_n\) base-3 digits is at least \(3^{\ell_n}\), while every integer with exactly \(\ell_n\) digits is smaller than \(3^{\ell_n}\). Therefore a least integer with down-variation \(n\), if one exists, must have exactly \(\ell_n\) digits.

### 2. Exact finite-horizon capacity

Let \(F(t,d)\) be the maximum possible down-variation contributed by \(t\) consecutive base-3 digit transitions when the digit immediately before those transitions is fixed to be \(d\in\{0,1,2\}\). It satisfies the Bellman recurrence
\[
F(0,d)=0,\qquad
F(t+1,d)=\max_{y\in\{0,1,2\}}\bigl(\max(d-y,0)+F(t,y)\bigr). \tag{2}
\]
Direct induction using only the three possible values of \(y\) gives
\[
F(2r,d)=2r\quad(r\ge1),\qquad
F(2r+1,d)=2r+d\quad(r\ge0). \tag{3}
\]
More explicitly, if \(F(2r,y)=2r\) for every \(y\), then (2) gives
\[
F(2r+1,d)=\max_y\bigl(\max(d-y,0)+2r\bigr)=2r+d,
\]
with unique maximizing next digit \(y=0\). If \(F(2r+1,y)=2r+y\) for every \(y\), then
\[
\max(d-y,0)+F(2r+1,y)=\max(d-y,0)+2r+y\le2r+2,
\]
with equality at \(y=2\); hence \(F(2r+2,d)=2r+2\). At the boundary digit \(d=0\), the maximizing digit \(y=2\) in this second step is unique.

In particular, a length-\(2q\) word whose first digit is \(s\in\{1,2\}\) has capacity
\[
F(2q-1,s)=2q-2+s. \tag{4}
\]

### 3. Tight words are forced to alternate

Suppose a length-\(2q\) word starts with \(s\in\{1,2\}\) and attains the capacity \(2q-2+s\) in (4). Then its digits are forced to be
\[
s\,0\,2\,0\,2\,0\cdots2\,0. \tag{5}
\]
For \(q=1\), attaining capacity already forces the second digit to be \(0\). For \(q\ge2\), equality in the Bellman recurrence propagates step by step:

- at the first digit \(s\), since the remaining even-horizon capacity is independent of the next digit, the unique maximizing next digit is \(0\);
- after the digit \(0\), the odd-horizon values in (3) increase strictly with the next digit, so the unique maximizing next digit is \(2\);
- after the digit \(2\), the remaining even-horizon capacity is again independent of the next digit, so the unique maximizing next digit is \(0\);
- this alternation continues through the final digit.

Hence the tight word is exactly (5).

### 4. Even indices

Let \(n=2k\), \(k\ge1\). Then \(\ell_n=2k\). A length-\(2k\) word beginning with \(1\) has capacity at most
\[
F(2k-1,1)=2k-1<2k,
\]
so no such word has down-variation \(2k\). A length-\(2k\) word beginning with \(2\) has capacity exactly \(2k\). Therefore every shortest witness begins with \(2\) and is capacity-tight. By the tight-word lemma it is uniquely
\[
(20)^k
\]
in base 3. Its value is
\[
E_k=\sum_{j=0}^{k-1}2\cdot3^{2j+1}
   =\frac{3(9^k-1)}4. \tag{6}
\]

### 5. Odd indices

Let \(n=2k+1\), \(k\ge0\). Then \(\ell_n=2k+2\). A shortest witness beginning with \(1\) has capacity
\[
F(2k+1,1)=2k+1,
\]
exactly the required variation. It is therefore capacity-tight, and the tight-word lemma forces its digits to be
\[
10(20)^k
\]
in base 3. Its value is
\[
O_k=3^{2k+1}+\sum_{j=0}^{k-1}2\cdot3^{2j+1}
   =\frac{15\cdot9^k-3}{4}. \tag{7}
\]
Any same-length word beginning with \(2\) is numerically larger than every same-length word beginning with \(1\), and any longer word is larger than every word of length \(2k+2\). Hence the base-3 integer \(10(20)^k\) is the least positive integer of down-variation \(2k+1\).

### 6. Agreement with A297444

The recurrence has the closed form
\[
a(n)=-\frac34-\frac{(-3)^n}{4}+3^n \qquad(n>0).
\]
This follows directly because its characteristic polynomial is
\[
r^3-r^2-9r+9=(r-1)(r-3)(r+3),
\]
and the initial values determine the displayed coefficients; equivalently, the formula can be substituted back into the recurrence and checked at the initial values.
If \(n=2k\), this simplifies to (6):
\[
a(2k)=\frac{3(9^k-1)}4=E_k.
\]
If \(n=2k+1\), it simplifies to (7):
\[
a(2k+1)=\frac{15\cdot9^k-3}{4}=O_k.
\]
Finally \(a(0)=1\), and \(1\) is indeed the least positive integer with no digit drops, hence down-variation \(0\). This completes the proof. \(\square\)

## Status and novelty audit

Verified facts:

- The local `oeisdata` export used was commit `091a90f51`, dated 2026-11-27 03:03:28 -0500.
- In that export, A297444 still says: “Conjecture: a(n) = least positive whose base-3 down-variation is n; see A297441.” No proof comment is present in the entry.
- A297444 is not one of the excluded completed targets A228945, A286062, or A293462.
- A focused web search for the exact phrase and for `base-3 down-variation least positive` found the OEIS entry/mirrors, but no independent published solution or proof announcement.

Inference, not a guarantee: the conjecture appears to have remained open in the OEIS record through the local export date. The audit is focused rather than an exhaustive literature review.

## Independent finite verification

The proof above is universal and does not depend on computation. The attached script `verify_A297444.py` independently checks:

1. the recurrence values against the digit patterns `(20)^k` and `10(20)^k` for \(0\le n\le40\);
2. their down-variations for the same range;
3. the exact finite-horizon capacity formula by brute force for \(0\le t\le8\);
4. exhaustive first occurrences among all positive integers up to \(a(14)=3,587,226\), confirming minimality for \(0\le n\le14\).

Reproduction command:

```bash
python3 verify_A297444.py
```

Expected output ends with:

```text
PASS: recurrence/digit/down-variation checks for 0<=n<=40
PASS: exact brute-force capacity formula checks for 0<=t<=8
PASS: exhaustive first-occurrence scan of all positive integers <= 3587226 for 0<=n<=14
```

## Exact target

- OEIS target: **A297444**
- Local entry: `oeisdata/seq/A297/A297444.seq`
- Related definition entry: **A297441**

## Best remaining leads in the assigned range

These were not completed here and should not be represented as results:

1. **A288732**: conjecture that its order-5 recurrence counts the lengths of iterates of the string mapping `00->1000, 10->01` starting at `00`. This is a strong future Lean target: finite-state string rewriting and additive length counting are well suited to the no-mathlib template used for A286062. Preliminary local simulation matched the stated lengths at least through the small iterates inspected.
2. **A297441**: a broader conjecture that every column eventually satisfies the recurrence \(c(n)=c(n-1)+9c(n-2)-9c(n-3)\). The A297444 result proves only the first-entry/minimizer sequence, not this whole-array statement.
3. **A295319**: the displayed conjecture about sums of decimal palindromes appears likely to follow directly from recurrence/formula lines already in the entry. It may be easy but mathematically shallow; a novelty audit should check whether it is merely an unremarked consequence rather than a substantive open problem.

## Limitations

- This is a rigorous conventional mathematical proof, not a Lean 4 formalization.
- No OEIS edit was submitted and no external person was contacted.
- The computation is corroborating evidence only; the theorem itself is proved universally in the proof section.
