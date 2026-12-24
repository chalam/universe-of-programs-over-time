main :: Dialogue
main = interact sortText

sortText :: String -> String
sortText s = unlines (map show (qsort (take n xs)))
             where (n:xs) = map read (words s)

qsort :: [Int] -> [Int]
qsort []     = []
qsort (x:xs) = qsort [y | y <- xs, y < x] ++ [x] ++ qsort [y | y <- xs, y >= x]
