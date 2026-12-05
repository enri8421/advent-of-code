condition1 :: [String] -> Maybe String -> String -> Bool
condition1 _ _ [] = False
condition1 _ Nothing [_] = False
condition1 _ Nothing (t1 : t2 : ts) = condition1 [] (Just [t1, t2]) ts
condition1 ps (Just p@[t1, t2]) (t : ts) = c || condition1 (p : ps) (Just new_pair) ts
  where
    new_pair = [t2, t]
    c = new_pair `elem` ps

condition2 :: Maybe Char -> Maybe Char -> String -> Bool
condition2 _ _ [] = False
condition2 prev' prev (t : ts) = c || condition2 prev (Just t) ts
  where
    c = case prev' of
      Just prev -> prev == t
      Nothing -> False

rowLogic :: String -> Bool
rowLogic ts = condition2 Nothing Nothing ts && condition1 [] Nothing ts

logic :: String -> Int
logic ts = sum (map (\t -> if rowLogic t then 1 else 0) (lines ts))

main :: IO ()
main = getContents >>= print . logic
