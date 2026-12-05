findIndex :: String -> Int -> Int -> Int
findIndex (t : ts) floor idx =
  if floor == -1
    then idx
    else findIndex ts (floor + delta) (idx + 1)
  where
    delta = if t == '(' then 1 else -1

logic :: String -> Int
logic text = findIndex text 0 0

main :: IO ()
main = getContents >>= print . logic
