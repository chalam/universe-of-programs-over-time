# Does an unfamiliar rule make a prompt longer than it makes the program?

Written and committed before any prompt was requested or measured.

**Claim being tested.** Prompt length depends on how unfamiliar a program is, not only on how big it is.

**Pairs.** Each of the ten programs has two versions. *Familiar* is the existing Python 3 program. *Unfamiliar* swaps one well-known rule for an invented one, with as little change to the code as possible.

| Program | Known rule | Invented rule |
|---|---|---|
| hello | HELLO, WORLD | VOTLE, KRAMB |
| primes | a kept number crosses out its multiples | a kept number i crosses out 2i+1, 3i+1, 4i+1 and so on |
| sort | ascending | by last digit, ties ascending |
| words | a word's count goes up by 1 each time | it goes up by the word's position on its line |
| queens | diagonals reach across the board | diagonals reach only three squares |
| payroll | hours over 40 at time and a half | only hours 31 to 40 at time and a half |
| linear | the terms of an equation are added | they are alternately added and subtracted |
| calc | `* /` bind tighter than `+ -` | `+ -` bind tighter than `* /` |
| lisp | COND takes the first clause whose test is true | COND takes the first clause whose test is NIL |
| editor | moved lines keep their order | moved lines are reversed |

**Tests.** The unfamiliar versions get their own tests. Expected output comes from separately written code or by hand, never from the program being measured. The familiar program must fail them.

**Prompts.** Three fresh Claudes each see one program with its comments removed, and write the request that would get the same behavior. They don't see the other version, the rule table or the purpose. The instructions are identical for both versions.

**What counts.** The middle-length prompt of the three goes to three fresh Claudes that see only the prompt. It counts if all three programs pass every test. If not, the longest is tried, then the shortest. If none passes, the pair counts against the claim.

**Measure.** Characters without blanks, for prompt and for program (comments removed). Growth is the unfamiliar size divided by the familiar size.

**Decision.** The claim is supported if the prompt grows more than the program in at least 9 of 10 pairs. A tie counts against it. By chance, 9 or more would happen about 1% of the time.

**Known in advance**
- hello has no rule to swap, only its text, so a tie is likely. The other nine would then all have to agree.
- An invented rule must be spelled out, so some growth is expected. The size of the difference matters more than its direction.
- One changed rule is a large part of a small program and a tiny part of the editor, so the effect should shrink with size.

**Second check.** The same comparison using the programs Claude writes from the prompts, instead of the hand-written ones, in case the hand-written style decides the result.
