countCombinations :: Int -> [Int] -> Int
countCombinations t [] | t == 0 = 1
countCombinations t [] = 0
countCombinations t (b : bs) = countCombinations (t - b) bs + countCombinations t bs

logic :: String -> Int
logic = countCombinations 150 . map read . lines

main :: IO ()
main = getContents >>= print . logic
