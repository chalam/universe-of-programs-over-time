main :: Dialogue
main = interact (unlines . map showCount . count . concat . map words . tail . lines)
       where showCount (n, w) = w ++ " " ++ show n

count :: [String] -> [(Int, String)]
count ws = sortBy before (tally (sortBy (<) ws))
           where before (m, v) (n, w) = m > n || m == n && v < w

tally :: [String] -> [(Int, String)]
tally []     = []
tally (w:ws) = (1 + length same, w) : tally rest
               where (same, rest) = span (== w) ws

sortBy :: (a -> a -> Bool) -> [a] -> [a]
sortBy _ []          = []
sortBy before (x:xs) = sortBy before [y | y <- xs, before y x] ++ [x]
                       ++ sortBy before [y | y <- xs, not (before y x)]
