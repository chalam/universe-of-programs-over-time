type Lines = [String]
data State = State Lines [Lines]    -- the text, and the text before the last change if any
data Edit  = Bad | Changed Lines | Output Lines

main :: Dialogue
main = interact (unlines . run (State [] []) . lines)

run :: State -> Lines -> Lines
run _ ("Q":_) = []
run st (('A':n):input) = output ++ run st' (drop 1 rest)
  where (new, rest)     = span (/= ".") input
        (st', output)   = execute st (insert (read n) new (textOf st))
run st (command:input) = output ++ run st' input
  where (st', output)   = execute st (perform st command)

textOf :: State -> Lines
textOf (State ls _) = ls

execute :: State -> Edit -> (State, Lines)
execute st Bad                     = (st, ["?"])
execute st (Output ls)             = (st, ls)
execute (State old _) (Changed ls) = (State ls [old], [])

perform :: State -> String -> Edit
perform _ [] = Bad
perform (State ls previous) (c:args) = command c (map read (words numbers))
  where command 'D' [m, n]    = delete m n ls
        command 'M' [m, n, k] = move m n k ls
        command 'S' [n]       = substitute n old new ls
        command 'P' [m, n] | valid m n ls = Output (map display (slice m n numbered))
        command 'F' _         = Output [display l | l <- numbered, old `isIn` snd l]
        command 'U' _ | previous /= [] = Changed (head previous)
        command _ _           = Bad
        (numbers, pattern)    = span (/= '/') args
        (old, rest)           = span (/= '/') (drop 1 pattern)
        new                   = takeWhile (/= '/') (drop 1 rest)
        numbered              = zip [1..] ls
        display (n, l)        = show n ++ " " ++ l

valid :: Int -> Int -> [a] -> Bool
valid m n ls = 1 <= m && m <= n && n <= length ls

slice :: Int -> Int -> [a] -> [a]
slice m n ls = take (n - m + 1) (drop (m - 1) ls)

insert :: Int -> Lines -> Lines -> Edit
insert k new ls | 0 <= k && k <= length ls = Changed (take k ls ++ new ++ drop k ls)
                | otherwise                = Bad

without :: Int -> Int -> Lines -> Lines
without m n ls = take (m - 1) ls ++ drop n ls

delete :: Int -> Int -> Lines -> Edit
delete m n ls | valid m n ls = Changed (without m n ls)
              | otherwise    = Bad

move :: Int -> Int -> Int -> Lines -> Edit
move m n k ls
  | not (valid m n ls) || m <= k && k < n || k > length ls = Bad
  | k < m     = insert k (slice m n ls) (without m n ls)
  | otherwise = insert (k - (n - m + 1)) (slice m n ls) (without m n ls)

substitute :: Int -> String -> String -> Lines -> Edit
substitute n old new ls
  | valid n n ls && old `isIn` line = Changed (take (n - 1) ls ++ [replace line] ++ drop n ls)
  | otherwise                       = Bad
  where line      = ls !! (n - 1)
        replace s | old `isPrefix` s = new ++ drop (length old) s
                  | otherwise        = head s : replace (tail s)

isPrefix, isIn :: String -> String -> Bool
isPrefix s t = take (length s) t == s
isIn s t     = or [isPrefix s (drop i t) | i <- [0 .. length t]]
