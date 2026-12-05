import Data.Bits
import qualified Data.Map as Map
import Data.Maybe
import Data.Word
import Text.Read

type Circuit = Map.Map String [String]

type Cache = Map.Map String Word16

parse :: [String] -> Map.Map String [String]
parse [] = Map.empty
parse (l : ls) = Map.insert k v (parse ls)
  where
    ws = words l
    k = last ws
    v = init (init ws)

combineNodes :: Circuit -> Cache -> (Word16 -> Word16 -> Word16) -> String -> String -> (Word16, Cache)
combineNodes m c op a b = (op x1 x2, c'')
  where
    (x1, c') = eval m c a
    (x2, c'') = eval m c' b

transformNode :: Circuit -> Cache -> (Word16 -> Word16) -> String -> (Word16, Cache)
transformNode m c op a = (op x, c')
  where
    (x, c') = eval m c a

readMaybeInt :: String -> Maybe Word16
readMaybeInt = readMaybe

evalNode :: Circuit -> Cache -> String -> Maybe [String] -> (Word16, Cache)
evalNode m c x Nothing = (fromMaybe (error ("Key " ++ x ++ " Not found")) (readMaybeInt x), c)
evalNode m c _ (Just [a, "AND", b]) = combineNodes m c (.&.) a b
evalNode m c _ (Just [a, "OR", b]) = combineNodes m c (.|.) a b
evalNode m c _ (Just [a, "LSHIFT", n]) = transformNode m c (\x -> shiftL x (read n)) a
evalNode m c _ (Just [a, "RSHIFT", n]) = transformNode m c (\x -> shiftR x (read n)) a
evalNode m c _ (Just ["NOT", a]) = transformNode m c complement a
evalNode m c _ (Just [v]) = case readMaybeInt v of
  Nothing -> eval m c v
  Just x -> (x, c)
evalNode _ _ x (Just v) = error ("Unparsable key " ++ show x ++ " found with value " ++ show v)

eval :: Circuit -> Cache -> String -> (Word16, Cache)
eval m c x = case Map.lookup x c of
  Just v -> (v, c)
  Nothing -> (v, Map.insert x v c')
    where
      (v, c') = evalNode m c x (Map.lookup x m)

logic :: String -> Word16
logic ts = fst (eval m c "a")
  where
    m = (parse . lines) ts
    x = fst (eval m Map.empty "a")
    c = Map.insert "b" x Map.empty

main :: IO ()
main = getContents >>= print . logic
