countCombinations :: Int -> [Int] -> (Int, Int) -- Return: Number of bottles/optimal solutions
countCombinations t [] | t == 0 = (0, 1)
countCombinations t [] = (100000000, -1)
countCombinations t (b : bs) = (n, s)
  where
    (n1, s1) = countCombinations (t - b) bs
    (n2, s2) = countCombinations t bs
    (n, s)
      | n1 == -1 = (n2, s2)
      | n2 == -1 = (n1, s1)
      | n1 + 1 < n2 = (n1 + 1, s1)
      | n1 + 1 > n2 = (n2, s2)
      | otherwise = (n2, s1 + s2)

logic :: String -> Int
logic = snd . countCombinations 150 . map read . lines

main :: IO ()
main = getContents >>= print . logic
