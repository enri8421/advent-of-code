import Data.List
import qualified Data.Map as Map
import Data.Maybe
import qualified Data.Set as Set

type Edge = (String, String)

type E = Map.Map (String, String) Int

type V = Set.Set String

type G = (E, V)

parse :: [String] -> G
parse [] = (Map.empty, Set.empty)
parse (l : ls) = (Map.insert (u, v) d es, Set.insert u vs)
  where
    [u, _, gl, ds, _, _, _, _, _, _, v] = words (init l)
    d = (if gl == "gain" then 1 else -1) * read ds
    (es, vs) = parse ls

computeLength :: E -> String -> [String] -> Int
computeLength _ _ [] = 0
computeLength es u (v : p) = d1 + d2 + computeLength es v p
  where
    d1 = fromMaybe (error ("Key not found " ++ show (u, v))) (Map.lookup (u, v) es)
    d2 = fromMaybe (error ("Key not found " ++ show (v, u))) (Map.lookup (v, u) es)

logic :: String -> Int
logic ts = maximum (map (\p -> computeLength es (last p) p) ps)
  where
    (es, vs) = (parse . lines) ts
    ps = (permutations . Set.toList) vs

main :: IO ()
main = getContents >>= print . logic
