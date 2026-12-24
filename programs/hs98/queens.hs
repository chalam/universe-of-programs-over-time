main :: IO ()
main = do
  putStrLn (unwords (map show (head solutions)))
  putStrLn (show (length solutions) ++ " SOLUTIONS")
  where solutions = map reverse (queens 8)

queens :: Int -> [[Int]]
queens 0 = [[]]
queens k = [c : cs | cs <- queens (k - 1), c <- [1 .. 8], safe c cs]

safe :: Int -> [Int] -> Bool
safe c cs = and [c /= d && abs (c - d) /= n | (d, n) <- zip cs [1 ..]]
