import List (groupBy)
import Numeric (showFFloat)

data Employee = Employee { dept, name :: String, hours, rate :: Int }

main :: IO ()
main = interact (report . map (employee . words) . tail . lines)

employee :: [String] -> Employee
employee [d, n, h, r] = Employee d n (read h) (read r)

report :: [Employee] -> String
report es = concatMap deptReport (groupBy sameDept es) ++ "GRAND TOTAL " ++ total es ++ "\n"
  where sameDept a b = dept a == dept b

deptReport :: [Employee] -> String
deptReport es = unlines (map line es ++ ["DEPT " ++ dept (head es) ++ " TOTAL " ++ total es])
  where line e = unwords [dept e, name e, show (hours e), dollars (gross e)]

gross :: Employee -> Double
gross e = (fromIntegral h + fromIntegral (max 0 (h - 40)) / 2) * fromIntegral (rate e)
  where h = hours e

total :: [Employee] -> String
total = dollars . sum . map gross

dollars :: Double -> String
dollars cents = showFFloat (Just 2) (cents / 100) ""
