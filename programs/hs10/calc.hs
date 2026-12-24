type Vars   = [(Char, Integer)]
data Result = Error | Value Integer String   -- the value and the rest of the input

main :: Dialogue
main = interact (unlines . run [] . statements . lines)
       where statements (n:ls) = take (read n) ls

skip :: String -> String
skip = dropWhile isSpace

run :: Vars -> [String] -> [String]
run _ []        = []
run vars (s:ss) = statement (skip s)
  where statement (v:s') | isUpper v = assignment v (skip s')
        statement _      = output (value s)
        assignment v ('=':e) = assign v (value e)
        assignment _ _       = output (value s)
        assign v (Value n _) = run ((v, n):vars) ss
        assign _ Error       = output Error
        output (Value n _)   = show n : run vars ss
        output Error         = "ERROR" : run vars ss
        value e              = finish (expression vars e)
        finish (Value n "")  = Value n ""
        finish _             = Error

-- Feed the value and the remaining input of one result to the next step.
next :: Result -> (Integer -> String -> Result) -> Result
next Error _       = Error
next (Value n s) f = f n (skip s)

expression, term, factor :: Vars -> String -> Result
expression vars s = next (term vars s) more
  where more a ('+':r) = next (term vars r) (\b -> more (a + b))
        more a ('-':r) = next (term vars r) (\b -> more (a - b))
        more a r       = Value a r

term vars s = next (factor vars s) more
  where more a ('*':r) = next (factor vars r) (\b -> more (a * b))
        more a ('/':r) = next (factor vars r) (divide a)
        more a r       = Value a r
        divide _ 0 _   = Error
        divide a b r   = more (truncated a b) r

truncated :: Integer -> Integer -> Integer
truncated a b = signum a * signum b * (abs a `div` abs b)

factor vars s = atom (skip s)
  where atom ('-':r) = next (factor vars r) (\a r' -> Value (negate a) r')
        atom ('(':r) = next (expression vars r) close
        atom (c:r) | isUpper c = Value (lookUp c vars) r
                   | isDigit c = Value (read digits) rest
                   where (digits, rest) = span isDigit (c:r)
        atom _       = Error
        close a (')':r) = Value a r
        close _ _       = Error

lookUp :: Char -> Vars -> Integer
lookUp v vars = head ([n | (w, n) <- vars, w == v] ++ [0])
