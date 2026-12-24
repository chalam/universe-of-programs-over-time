import List (maximumBy, delete)
import Numeric (showFFloat)

type Row = [Double]

main :: IO ()
main = interact (showSolution . solve . matrix . words)

matrix :: [String] -> [Row]
matrix (n : xs) = rows (map read xs)
  where size    = read n + 1
        rows [] = []
        rows ys = take size ys : rows (drop size ys)

showSolution :: Maybe Row -> String
showSolution Nothing   = "SINGULAR\n"
showSolution (Just xs) = unlines (zipWith line [1 :: Int ..] xs)
  where line i x = "X " ++ show i ++ " = " ++ showFFloat (Just 3) x ""

-- Eliminate the first column, solve the smaller system, substitute back.
solve :: [Row] -> Maybe Row
solve [] = Just []
solve rows
  | abs p < 1e-4 = Nothing
  | otherwise    = do
      xs <- solve (map eliminate (delete pivot rows))
      return ((last ps - sum (zipWith (*) ps xs)) / p : xs)
  where pivot@(p : ps)     = maximumBy bySize rows
        bySize a b         = compare (abs (head a)) (abs (head b))
        eliminate (y : ys) = zipWith (\a b -> b - y / p * a) ps ys
