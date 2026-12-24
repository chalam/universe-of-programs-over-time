# Pilot review: modern languages and prompts

[ran]: passes the existing tests in a scratch copy. [recall]: not looked up. I checked the Haskell 1.0 Report from haskell.org.

## Must fix

**1. f90: two Fortran 95 features.** `I0` and `MINLOC(..., DIM=)` arrived in F95 [recall, high confidence]. The harness's `-std=f95` cannot notice. Line counts do not change. [ran]
- Both files: `'(i0)'` becomes `'(i6)'`.
- sort: declare `integer :: n, i, j(1)`, then
```
j = i - 1 + minloc(a(i:n))
a((/i, j(1)/)) = a((/j(1), i/))
```
- Make run.py reject both.

**2. hs10 and hs98 primes are not sieves.** `x mod p /= 0` is trial division. The spec says "using a sieve", and every other column here crosses off multiples. Both versions had `accumArray`.

hs98 (7 to 9 lines) [ran]:
```haskell
import Array

main :: IO ()
main = do
  n <- readLn
  mapM_ print (primes n)

primes :: Int -> [Int]
primes n = [i | (i, False) <- assocs composite]
  where composite = accumArray (||) False (2, n)
                      [(j, True) | i <- [2 .. n], j <- [2 * i, 3 * i .. n]]
```
hs10 (9 to 6 lines, including fix 3). Arrays are in the 1.0 Prelude and associations are written `:=`:
```haskell
main :: Dialogue
main = interact (\s -> unlines (map show (primes (read s))))

primes :: Int -> [Int]
primes n = [i | i := False <- assocs composite]
           where composite = accumArray (||) False (2, n)
                               [j := True | i <- [2 .. n], j <- [2*i, 3*i .. n]]
```
Dialogue10.hs needs `infix 1 :=`, `data Assoc a b = a := b`, and wrappers for `accumArray` and `assocs`. [ran that way]

**3. hs10 is padded relative to hs98.** The 1.0 Report defines `interact :: (String->String)->Dialogue` and allows the module header to be omitted. Only hs98 uses them.
- Drop `module Main where` everywhere: hello goes from 3 to 2 lines.
- sort: `main = interact sortText`, 10 to 8 lines. [ran]
- Keep the quicksort: I found no sort in the 1.0 Report.

**4. py0 primes does by hand what `range` did.** Three-argument `range` works in the 0.9.1 interpreter (I ran it). Replace the `while` loop, 11 to 9 lines [ran]:
```
		for j in range(2 * i, n + 1, i):
			composite[j] = 1
```
The rest is right.

**5. js1 sort: one bug, one inconsistency.**
- Without a newline after the last number it prints `NaN` (reproduced). Use `text = form.input.value + "\n";`.
- sort strips blanks before `parseInt`; primes does not, on equally padded input. I do not know whether Navigator 2's `parseInt` skipped blanks. Without evidence that it failed, delete `trimLeft` (50 to 45 lines) [ran]; otherwise add it to primes.

**6. j17 sort is golfed (judgement).** `IntStream.generate(in::nextInt).limit(count).sorted()` feeds a side-effecting supplier to a stream documented as unordered. Mainstream version, 9 to 15 lines [ran]:
```java
var numbers = new int[in.nextInt()];
for (int i = 0; i < numbers.length; i++) {
    numbers[i] = in.nextInt();
}
Arrays.sort(numbers);
for (int x : numbers) {
    System.out.println(x);
}
```
Import `java.util.Arrays` instead of `IntStream`.

**7. Prompts.**
- *primes* omits the sieve: `Read N. Using a sieve, print every prime from 2 to N, one per line.`
- *payroll* leaks: `101 HOPPER 40 100.00` is the first output line of payroll.1. Use `417 PERLIS 30 90.00` and `DEPT 417 TOTAL 239.50`.
- *words* never says what separates words. Add `Words are separated by blanks.` and `one word per line` (3 to 4 lines).
- *calc* omits the blanks rule and adds "(but not unary plus)", which the spec lacks. Drop that and add `Blanks may appear between tokens.` (7 to 8 lines)
- *lisp* says functions can be passed as arguments. The tests need it (`MAP`), so add it to the spec. Also write `EQ (symbols and integers)`.

**8. Spec: calc blanks.** "Blanks insignificant" makes `3 4` equal 34, as in FORTRAN, but the test expects `ERROR`. Say: "Blanks may separate tokens; two adjacent operands are an error."

**9. Hidden prompt text.** run_claude.py adds a 33-word system prompt (Python 3, stdin/stdout, standard library only), about 3 lines against hello's 1. Count or disclose it.

**10. count.py.**
- *Prompt lines depend on wrap width.* Reflowed at 40, 72 and 100 columns, the ten prompts total 91, 52 and 40 lines (55 as written). Pilot prompts average 51 characters a line; code averages 16 to 38. Show tokens beside lines, and state the wrap width.
- *Token bugs that will affect later programs.* `(list 'quote 'cond 'x)` counts 7, should be 9; `xs' ys'` in Haskell also miscounts. For cl and lisp15, drop the single-quote string alternative. For Haskell use `'(?:\\.[^'\n]*|[^\\'\n])'|[A-Za-z_][\w']*` and remove the apostrophe substitution.
- *f-strings and template literals* count as one token whatever they contain. Fix or disclose.

## Disclose, no code change

- **js1 HTML:** 7 of 8 lines in hello and 14 in each of the others are markup. Counting it is fair, but also publish script-only counts.
- **cl:** extended `LOOP` is ANSI (1994), not CLtL1 (1984) [recall, high confidence]. Plot this column at 1994.
- **js1 date:** Navigator 2.0 shipped in early 1996; 1995 is the announcement and betas [recall].

## Clean

The py3, es6, cl and j10 programs; hs98 sort; hand-written sorts in j10 and js1, and js1's `MakeArray` [recall]; the hello, sort, queens, linear and editor prompts.
