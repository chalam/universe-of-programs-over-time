import Array

main :: IO ()
main = do
  n <- readLn
  mapM_ print (primes n)

primes :: Int -> [Int]
primes n = [i | (i, False) <- assocs composite]
  where composite = accumArray (||) False (2, n)
                      [(j, True) | i <- [2 .. n], j <- [2 * i, 3 * i .. n]]
