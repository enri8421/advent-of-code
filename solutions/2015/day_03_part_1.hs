countHouses :: [(Int, Int)] -> Int -> String -> Int
countHouses ((x, y) : history) count (t : ts) = countHouses (new_pos : (x, y) : history) new_count ts
  where
    new_pos = case t of
      '<' -> (x - 1, y)
      '>' -> (x + 1, y)
      '^' -> (x, y + 1)
      'v' -> (x, y - 1)
      _ -> (x, y)
    new_count = count + (if new_pos `elem` history then 0 else 1)
countHouses _ count [] = count

logic :: String -> Int
logic = countHouses [(0, 0)] 1

main :: IO ()
main = getContents >>= print . logic
