main :: Dialogue
main = appendChan stdout answer abort done
       where answer    = unwords (map show (head solutions)) ++ "\n"
                         ++ show (length solutions) ++ " SOLUTIONS\n"
             solutions = map reverse (queens 8)

queens :: Int -> [[Int]]
queens 0     = [[]]
queens (n+1) = [c:cs | cs <- queens n, c <- [1..8], safe c cs]

safe :: Int -> [Int] -> Bool
safe c cs = and [c /= d && abs (c - d) /= n | (d, n) <- zip cs [1..]]
