data Solution = Singular | Solution [Double]

main :: Dialogue
main = interact (showSolution . solve . matrix . words)

matrix :: [String] -> [[Double]]
matrix (n:xs) = rows (map read xs)
                where size    = read n + 1
                      rows [] = []
                      rows ys = take size ys : rows (drop size ys)

showSolution :: Solution -> String
showSolution Singular      = "SINGULAR\n"
showSolution (Solution xs) = unlines (zipWith line [1..] xs)
                             where line i x = "X " ++ show i ++ " = " ++ fixed x

fixed :: Double -> String
fixed x | x < 0     = "-" ++ fixed (negate x)
        | otherwise = show (n `div` 1000) ++ "." ++ tail (show (1000 + n `mod` 1000))
        where n = round (x * 1000)

-- Eliminate the first column, solve the smaller system, substitute back.
solve :: [[Double]] -> Solution
solve [] = Solution []
solve rows
  | abs p < 0.0001 = Singular
  | otherwise      = back (solve (map eliminate others))
  where (p:ps, others)      = pivot rows
        eliminate (y:ys)    = zipWith (\a b -> b - y / p * a) ps ys
        back Singular       = Singular
        back (Solution xs)  = Solution ((last ps - sum (zipWith (*) ps xs)) / p : xs)

pivot :: [[Double]] -> ([Double], [[Double]])
pivot [r]    = (r, [])
pivot (r:rs) | abs (head r) >= abs (head best) = (r, rs)
             | otherwise                       = (best, r:others)
             where (best, others) = pivot rs
