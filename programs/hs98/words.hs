import List (group, sort, sortBy)

main :: IO ()
main = interact (unlines . map showCount . count . concatMap words . tail . lines)
  where showCount (n, w) = w ++ " " ++ show n

count :: [String] -> [(Int, String)]
count ws = sortBy order [(length g, head g) | g <- group (sort ws)]
  where order (m, v) (n, w) = compare (n, v) (m, w)
