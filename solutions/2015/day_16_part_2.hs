import qualified Data.Map as Map

type P = Map.Map String Int

clue :: P
clue =
  Map.fromList
    [ ("children", 3),
      ("cats", 7),
      ("samoyeds", 2),
      ("pomeranians", 3),
      ("akitas", 0),
      ("vizslas", 0),
      ("goldfish", 5),
      ("trees", 3),
      ("cars", 2),
      ("perfumes", 1)
    ]

isCompatible :: P -> [String] -> Bool
isCompatible _ [] = True
isCompatible _ [_] = error "Something went wrong during parsing"
isCompatible gt (p : v : ps) = check && isCompatible gt ps
  where
    check = case (Map.lookup p gt, p) of
      (Nothing, _) -> True
      (Just t, "cats") -> t < read v
      (Just t, "trees") -> t < read v
      (Just t, "pomeranians") -> t > read v
      (Just t, "goldfish") -> t > read v
      (Just t, _) -> t == read v

logic :: String -> Int
logic ts = if length as' == 1 then (fst . head) as' else -1
  where
    as = map (tail . tail . words . filter (/= ',') . filter (/= ':')) (lines ts)
    as' = filter (\(i, e) -> isCompatible clue e) (zip [1 ..] as)

main :: IO ()
main = getContents >>= print . logic
