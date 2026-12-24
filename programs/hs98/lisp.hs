import Char (isDigit, isSpace)
import List (mapAccumL)

data Value = Nil | Symbol String | Number Integer | Pair Value Value
  deriving Eq

type Env = [(String, Value)]

main :: IO ()
main = interact (unlines . snd . mapAccumL step [] . expressions . lines)
  where expressions (n : ls) = take (read n) ls

instance Show Value where
  show Nil        = "NIL"
  show (Symbol s) = s
  show (Number n) = show n
  show (Pair a d) = "(" ++ show a ++ rest d ++ ")"
    where rest Nil        = ""
          rest (Pair a d) = " " ++ show a ++ rest d
          rest atom       = " . " ++ show atom

tokens :: String -> [String]
tokens [] = []
tokens s@(c : cs)
  | isSpace c        = tokens cs
  | c `elem` "()."   = [c] : tokens cs
  | otherwise        = let (t, r) = break (`elem` "(). ") s in t : tokens r

parse :: [String] -> (Value, [String])
parse ("(" : ts)   = parseRest ts
parse ("NIL" : ts) = (Nil, ts)
parse (t : ts)
  | all isDigit t                    = (Number (read t), ts)
  | head t == '-' && length t > 1    = (Number (negate (read (tail t))), ts)
  | otherwise                        = (Symbol t, ts)

parseRest :: [String] -> (Value, [String])
parseRest (")" : ts) = (Nil, ts)
parseRest ("." : ts) = let (v, _ : ts') = parse ts in (v, ts')
parseRest ts         = (Pair a d, ts'')
  where (a, ts')  = parse ts
        (d, ts'') = parseRest ts'

items :: Value -> [Value]
items (Pair a d) = a : items d
items _          = []

truth :: Bool -> Value
truth b = if b then Symbol "T" else Nil

step :: Env -> String -> (Env, String)
step globals line = case items x of
    [Symbol "DEFINE", Symbol name, e] -> ((name, eval globals e) : globals, name)
    _                                 -> (globals, show (eval globals x))
  where x = fst (parse (tokens line))

eval :: Env -> Value -> Value
eval env x@(Symbol s) = maybe x id (lookup s env)
eval env x@(Pair f args) = case (f, items args) of
    (Symbol "QUOTE", [v])    -> v
    (Symbol "LAMBDA", _)     -> x
    (Symbol "COND", clauses) -> cond (map items clauses)
    (_, es)                  -> apply env (eval env f) (map (eval env) es)
  where cond [] = Nil
        cond ([p, e] : cs)
          | eval env p /= Nil = eval env e
          | otherwise         = cond cs
eval _ x = x

apply :: Env -> Value -> [Value] -> Value
apply _ (Symbol f) args = builtin f args
apply env f args        = eval (zip params args ++ env) body
  where [_, ps, body] = items f
        params        = [p | Symbol p <- items ps]

builtin :: String -> [Value] -> Value
builtin "CAR" [Pair a _]                     = a
builtin "CDR" [Pair _ d]                     = d
builtin "CONS" [a, d]                        = Pair a d
builtin "ATOM" [Pair _ _]                    = Nil
builtin "ATOM" [_]                           = truth True
builtin "EQ" [a, b]                          = truth (a == b)
builtin "PLUS" [Number a, Number b]          = Number (a + b)
builtin "DIFFERENCE" [Number a, Number b]    = Number (a - b)
builtin "TIMES" [Number a, Number b]         = Number (a * b)
builtin "LESSP" [Number a, Number b]         = truth (a < b)
