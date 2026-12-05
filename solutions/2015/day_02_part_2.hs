splitToInt :: String -> Char -> [Int]
splitToInt ts c = map read (words (map (\t -> if t == c then ' ' else t) ts))

computeArea :: [Int] -> Int
computeArea xs = (2 * (sum xs - maximum xs)) + product xs

rowLogic :: String -> Int
rowLogic ts = computeArea (splitToInt ts 'x')

logic :: String -> Int
logic ts = sum (map rowLogic (lines ts))

main :: IO ()
main = getContents >>= print . logic
