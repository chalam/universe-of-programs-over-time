import List (sort)

main :: IO ()
main = interact (unlines . map show . sort . numbers)

numbers :: String -> [Int]
numbers s = take n xs
  where (n : xs) = map read (words s)
