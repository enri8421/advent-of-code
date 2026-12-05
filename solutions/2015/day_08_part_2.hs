isSpecial :: Char -> Int
isSpecial c | c == '\\' || c == '"' = 1
isSpecial _ = 0

logic :: String -> Int
logic ts = foldl (\x s -> x + 2 + sum (map isSpecial s)) 0 (lines ts)

main :: IO ()
main = getContents >>= print . logic
