mainLogic :: String -> Int -> Int
mainLogic [] _ = 0
mainLogic (t : ts) e = delta + mainLogic ts e'
  where
    delta = if e == 0 then 1 else 0
    e'
      | e == 0 && (t == '\\') = 1 -- Start escaping
      | e == 1 && (t == '\\' || t == '"') = 0 -- End normal escaping
      | e == 1 && (t == 'x') = 2 -- Escape in case of 0x
      | e == 1 = error "Unknown escaped character"
      | e == 2 = 3 -- Escape also the next number
      | e == 3 = 0 -- Max escaping finished
      | otherwise = 0

logic :: String -> Int
logic ts = x - y
  where
    (x, y) = foldl (\(x, y) s -> (x + length s, y - 2 + mainLogic s 0)) (0, 0) (lines ts)

main :: IO ()
main = getContents >>= print . logic
