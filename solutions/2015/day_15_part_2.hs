type P = (Int, Int, Int, Int, Int)

getAllCombinations :: Int -> Int -> [[Int]]
getAllCombinations 1 t | t >= 0 = [[t]]
getAllCombinations 1 t = []
getAllCombinations n t = [x : xs | x <- [0 .. t], xs <- getAllCombinations (n - 1) (t - x)]

addTuples :: [Int] -> P -> Int -> [Int]
addTuples [x1, x2, x3, x4, x5] (y1, y2, y3, y4, y5) q = [x1 + q * y1, x2 + q * y2, x3 + q * y3, x4 + q * y4, x5 + q * y5]

computeScore :: [P] -> [Int] -> Int
computeScore ps qs = foldl (\q x -> if q <= 0 then 0 else x * q) 1 pst'
  where
    pst = foldl (\t (p, q) -> addTuples t p q) [0, 0, 0, 0, 0] (zip ps qs)
    pst' = if last pst == 500 then init pst else [0, 0, 0, 0]

logic :: String -> Int
logic ts = maximum ss
  where
    ps = map (parse . words . filter (/= ',')) (lines ts)
    parse [_, _, a, _, b, _, c, _, d, _, e] = (read a, read b, read c, read d, read e)
    ss = map (computeScore ps) (getAllCombinations (length ps) 100)

main :: IO ()
main = getContents >>= print . logic
