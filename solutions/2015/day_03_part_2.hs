countHouses :: [(Int, Int)] -> Int -> Bool -> String -> Int
countHouses ps@((ox, oy) : (x, y) : _) count santa (t : ts) =
  countHouses (new_pos : ps) new_count santa ts
  where
    new_pos = case t of
      '<' -> (x - 1, y)
      '>' -> (x + 1, y)
      '^' -> (x, y + 1)
      'v' -> (x, y - 1)
      _ -> (x, y)
    new_count = count + (if new_pos `elem` ps then 0 else 1)
countHouses _ count _ [] = count

logic :: String -> Int
logic = countHouses [(0, 0), (0, 0)] 1 True

main :: IO ()
main = getContents >>= print . logic
