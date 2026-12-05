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
parse (l : ls) = (es', vs')
  where
    [u, _, v, _, ds] = words l
    d = read ds
    (es, vs) = parse ls
    es' = Map.insert (v, u) d (Map.insert (u, v) d es)
    vs' = Set.insert v (Set.insert u vs)

computeLength :: E -> Maybe String -> [String] -> Int
computeLength _ Nothing p | length p <= 1 = error "Path of length <= 1 not supported"
computeLength ev Nothing (v : p) = computeLength ev (Just v) p
computeLength _ _ [] = 0
computeLength es (Just u) (v : p) = d + computeLength es (Just v) p
  where
    d = fromMaybe (error "Key not found") (Map.lookup (u, v) es)

logic :: String -> Int
logic ts = maximum (map (computeLength es Nothing) ps)
  where
    (es, vs) = (parse . lines) ts
    ps = (permutations . Set.toList) vs

main :: IO ()
main = getContents >>= print . logic
