data Value = Nil | Symbol String | Number Integer | Pair Value Value
             deriving (Eq)

type Env = [(String, Value)]

main :: Dialogue
main = interact (unlines . run [] . expressions . lines)
       where expressions (n:ls) = take (read n) ls

run :: Env -> [String] -> [String]
run _ []           = []
run globals (l:ls) = step (items x)
  where x = fst (parse (tokens l))
        step [Symbol "DEFINE", Symbol name, e] = name : run ((name, eval globals e):globals) ls
        step _                                 = display (eval globals x) : run globals ls

display :: Value -> String
display Nil        = "NIL"
display (Symbol s) = s
display (Number n) = show n
display (Pair a d) = "(" ++ display a ++ rest d ++ ")"
                     where rest Nil        = ""
                           rest (Pair a d) = " " ++ display a ++ rest d
                           rest atom       = " . " ++ display atom

tokens :: String -> [String]
tokens [] = []
tokens (c:cs) | isSpace c        = tokens cs
              | c `elem` "()."   = [c] : tokens cs
              | otherwise        = (c:t) : tokens r
              where (t, r) = span (\x -> not (x `elem` "(). ")) cs

parse :: [String] -> (Value, [String])
parse ("(":ts)   = parseRest ts
parse ("NIL":ts) = (Nil, ts)
parse (t:ts)     = (atom t, ts)
  where atom ('-':ds) | isNumber ds = Number (negate (read ds))
        atom ds       | isNumber ds = Number (read ds)
                      | otherwise   = Symbol ds
        isNumber ds   = ds /= "" && all isDigit ds

parseRest :: [String] -> (Value, [String])
parseRest (")":ts) = (Nil, ts)
parseRest (".":ts) = (v, tail ts')
                     where (v, ts') = parse ts
parseRest ts       = (Pair a d, ts'')
                     where (a, ts')  = parse ts
                           (d, ts'') = parseRest ts'

items :: Value -> [Value]
items (Pair a d) = a : items d
items _          = []

truth :: Bool -> Value
truth b = if b then Symbol "T" else Nil

eval :: Env -> Value -> Value
eval env (Symbol s) = head ([v | (name, v) <- env, name == s] ++ [Symbol s])
eval env (Pair f args) = form f (items args)
  where form (Symbol "QUOTE") [v]    = v
        form (Symbol "LAMBDA") _     = Pair f args
        form (Symbol "COND") clauses = cond (map items clauses)
        form _ es                    = apply env (eval env f) (map (eval env) es)
        cond []                      = Nil
        cond ([p, e]:cs) | eval env p /= Nil = eval env e
                         | otherwise         = cond cs
eval _ x = x

apply :: Env -> Value -> [Value] -> Value
apply _ (Symbol f) args = builtin f args
apply env f args        = eval (zip params args ++ env) body
                          where [_, ps, body] = items f
                                params        = [p | Symbol p <- items ps]

builtin :: String -> [Value] -> Value
builtin "CAR" [Pair a _]                  = a
builtin "CDR" [Pair _ d]                  = d
builtin "CONS" [a, d]                     = Pair a d
builtin "ATOM" [Pair _ _]                 = Nil
builtin "ATOM" [_]                        = truth True
builtin "EQ" [a, b]                       = truth (a == b)
builtin "PLUS" [Number a, Number b]       = Number (a + b)
builtin "DIFFERENCE" [Number a, Number b] = Number (a - b)
builtin "TIMES" [Number a, Number b]      = Number (a * b)
builtin "LESSP" [Number a, Number b]      = truth (a < b)
