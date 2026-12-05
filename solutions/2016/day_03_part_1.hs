import Data.List (sort)

triangle :: [Int] -> Bool
triangle [l1, l2, l3] = (l1 + l2 > l3) && (l1 + l3 > l2) && (l2 + l3 > l1)
triangle _ = error "Invalid input"

logic :: String -> Int
logic ts = sum (map (fromEnum . triangle . map read . words) (lines ts))

main :: IO ()
main = getContents >>= print . logic
