checkString :: Int -> Bool -> Bool -> Maybe Char -> String -> Bool
checkString n c f _ [] = n >= 3 && c && f
checkString n c f prev (t : ts) = checkString n' c' f' (Just t) ts
  where
    n' = n + if t `elem` "aeiou" then 1 else 0
    c' =
      c || case prev of
        Just prev -> prev == t
        Nothing -> False
    f' =
      f && case prev of
        Just prev -> [prev, t] `notElem` ["ab", "cd", "pq", "xy"]
        Nothing -> True

rowLogic :: String -> Bool
rowLogic = checkString 0 False True Nothing

logic :: String -> Int
logic ts = sum (map (\t -> if rowLogic t then 1 else 0) (lines ts))

main :: IO ()
main = getContents >>= print . logic
