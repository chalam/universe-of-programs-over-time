import Char (isDigit, isSpace, isUpper)

type Vars     = [(Char, Integer)]
type Parser a = String -> Maybe (a, String)

main :: IO ()
main = interact (unlines . run [] . statements . lines)
  where statements (n : ls) = map (filter (not . isSpace) . mark) (take (read n) ls)

-- Keep "3 4" and "A B" apart before blanks are dropped.
mark :: String -> String
mark (a : ' ' : s) = case dropWhile isSpace s of
  (b : _) | operand a && operand b -> a : '?' : mark s
  _                                -> a : mark s
  where operand c = isDigit c || isUpper c
mark (a : s) = a : mark s
mark []      = []

run :: Vars -> [String] -> [String]
run _ [] = []
run vars (s : ss) = case s of
    (v : '=' : e) | isUpper v -> case value e of
      Just n  -> run ((v, n) : vars) ss
      Nothing -> "ERROR" : run vars ss
    _ -> maybe "ERROR" show (value s) : run vars ss
  where value e = case expression vars e of
          Just (n, "") -> Just n
          _            -> Nothing

expression, term, factor :: Vars -> Parser Integer
expression vars s = term vars s >>= more
  where more (a, '+' : r) = do { (b, r') <- term vars r; more (a + b, r') }
        more (a, '-' : r) = do { (b, r') <- term vars r; more (a - b, r') }
        more result       = Just result

term vars s = factor vars s >>= more
  where more (a, '*' : r) = do { (b, r') <- factor vars r; more (a * b, r') }
        more (a, '/' : r) = do
          (b, r') <- factor vars r
          if b == 0 then Nothing else more (a `quot` b, r')
        more result       = Just result

factor vars ('-' : r) = do { (a, r') <- factor vars r; return (negate a, r') }
factor vars ('(' : r) = case expression vars r of
  Just (a, ')' : r') -> Just (a, r')
  _                  -> Nothing
factor vars s@(c : r)
  | isDigit c = let (ds, r') = span isDigit s in Just (read ds, r')
  | isUpper c = Just (maybe 0 id (lookup c vars), r)
factor _ _ = Nothing
