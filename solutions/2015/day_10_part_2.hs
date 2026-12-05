mainLogic :: Char -> Int -> String -> String
mainLogic _ n [] | n == 0 = error "invalid state"
mainLogic c n [] = show n ++ [c]
mainLogic c n (t : ts) | c == t = mainLogic c (n + 1) ts
mainLogic c n (t : ts) | n == 0 = mainLogic t 1 ts
mainLogic c n (t : ts) = show n ++ [c] ++ mainLogic t 1 ts

logic :: String -> Int
logic ts = length (iterate (mainLogic 'x' 0) ts !! 50)

main :: IO ()
main = getContents >>= print . logic
