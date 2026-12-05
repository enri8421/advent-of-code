import Data.List
import Data.Maybe

getNext :: String -> String
getNext = reverse . incrementPos . reverse
  where
    incrementPos [] = []
    incrementPos (t : ts)
      | t == 'z' = 'a' : incrementPos ts
      | otherwise = succ t : ts

condition3 :: Maybe Char -> Bool -> String -> Bool
condition3 _ _ [] = False -- Base condition
condition3 Nothing b (t : ts) = condition3 (Just t) b ts -- nothing to match
condition3 (Just p) b (t : ts) | t == p = b || condition3 Nothing True ts
condition3 (Just p) b (t : ts) = condition3 (Just t) b ts

condition2 :: String -> Bool
condition2 = foldl (\b c -> b && c /= 'i' && c /= 'o' && c /= 'l') True

condition1 :: Maybe Char -> Bool -> String -> Bool
condition1 Nothing True _ = error "Invalid state 3"
condition1 Nothing _ [] = error "Invalid state 4"
condition1 Nothing _ (t : ts) = condition1 (Just t) False ts -- entry condition
condition1 _ _ [] = False -- Base condition
condition1 (Just p) b (t : ts) = (b && (succ p == t)) || condition1 (Just t) (succ p == t) ts

isGood :: String -> Bool
isGood s = condition2 s && condition3 Nothing False s && condition1 Nothing False s

logic1 :: String -> String
logic1 ts = fromMaybe (error "-") (find isGood (iterate getNext (getNext ts)))

logic :: String -> String
logic = logic1 . logic1

main :: IO ()
main = getContents >>= putStrLn . logic
