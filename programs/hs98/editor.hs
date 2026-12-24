import List (isPrefixOf, tails, findIndex)

data State = State { text :: [String], previous :: Maybe [String] }

main :: IO ()
main = interact (unlines . run (State [] Nothing) . lines)

run :: State -> [String] -> [String]
run _ ("Q" : _) = []
run st (('A' : n) : input) = output ++ run st' (drop 1 rest)
  where (new, rest)   = break (== ".") input
        (st', output) = execute st (insert (read n) new)
run st (command : input) = output ++ run st' input
  where (st', output) = perform st command

-- An edit gives the new text, or Nothing if it cannot be done.
type Edit = [String] -> Maybe [String]

perform :: State -> String -> (State, [String])
perform st (c : args) = case (c, map read (words numbers)) of
    ('D', [m, n])    -> execute st (delete m n)
    ('M', [m, n, k]) -> execute st (move m n k)
    ('S', [n])       -> execute st (substitute n old new)
    ('P', [m, n])
      | valid m n (text st) -> (st, map display (slice m n numbered))
    ('F', _)         -> (st, [display l | l <- numbered, old `isIn` snd l])
    ('U', _)         -> execute st (const (previous st))
    _                -> (st, ["?"])
  where (numbers, pattern) = break (== '/') args
        (old, rest)        = break (== '/') (drop 1 pattern)
        new                = takeWhile (/= '/') (drop 1 rest)
        numbered           = zip [1 :: Int ..] (text st)
        display (n, l)     = show n ++ " " ++ l
perform st [] = (st, ["?"])

execute :: State -> Edit -> (State, [String])
execute st edit = case edit (text st) of
  Just new -> (State new (Just (text st)), [])
  Nothing  -> (st, ["?"])

valid :: Int -> Int -> [a] -> Bool
valid m n ls = 1 <= m && m <= n && n <= length ls

slice :: Int -> Int -> [a] -> [a]
slice m n = take (n - m + 1) . drop (m - 1)

insert :: Int -> [String] -> Edit
insert k new ls
  | 0 <= k && k <= length ls = Just (take k ls ++ new ++ drop k ls)
  | otherwise                = Nothing

delete :: Int -> Int -> Edit
delete m n ls
  | valid m n ls = Just (take (m - 1) ls ++ drop n ls)
  | otherwise    = Nothing

move :: Int -> Int -> Int -> Edit
move m n k ls
  | m <= k && k < n = Nothing
  | otherwise       = do
      rest <- delete m n ls
      insert (if k < m then k else k - (n - m + 1)) (slice m n ls) rest

substitute :: Int -> String -> String -> Edit
substitute n old new ls
  | valid n n ls = do
      let line = ls !! (n - 1)
      i <- findIndex (old `isPrefixOf`) (tails line)
      let line' = take i line ++ new ++ drop (i + length old) line
      return (take (n - 1) ls ++ [line'] ++ drop n ls)
  | otherwise = Nothing

isIn :: String -> String -> Bool
isIn s = any (s `isPrefixOf`) . tails
