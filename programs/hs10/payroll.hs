data Employee = Employee String String Int Int  -- dept, name, hours, rate

main :: Dialogue
main = interact (report . map (employee . words) . tail . lines)

employee :: [String] -> Employee
employee [d, n, h, r] = Employee d n (read h) (read r)

dept :: Employee -> String
dept (Employee d _ _ _) = d

gross :: Employee -> Int
gross (Employee _ _ h r) = h * r + (max 0 (h - 40) * r) `div` 2

report :: [Employee] -> String
report es = concat (map deptReport (byDept es)) ++ "GRAND TOTAL " ++ total es ++ "\n"

byDept :: [Employee] -> [[Employee]]
byDept []     = []
byDept (e:es) = (e:same) : byDept rest
                where (same, rest) = span (\x -> dept x == dept e) es

deptReport :: [Employee] -> String
deptReport es = unlines (map line es ++ ["DEPT " ++ dept (head es) ++ " TOTAL " ++ total es])
                where line e@(Employee d n h _) = unwords [d, n, show h, dollars (gross e)]

total :: [Employee] -> String
total es = dollars (sum (map gross es))

dollars :: Int -> String
dollars cents = show (cents `div` 100) ++ "." ++ tail (show (100 + cents `mod` 100))
