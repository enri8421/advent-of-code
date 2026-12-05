splitToInt :: String -> Char -> [Int]
splitToInt ts c = map read (words (map (\t -> if t == c then ' ' else t) ts))

computeArea :: [Int] -> Int
computeArea [l, w, h] = 2 * sum ls + minimum ls
  where
    ls = [l * w, w * h, h * l]

rowLogic :: String -> Int
rowLogic ts = computeArea (splitToInt ts 'x')

logic :: String -> Int
logic ts = sum (map rowLogic (lines ts))

main :: IO ()
main = getContents >>= print . logic
