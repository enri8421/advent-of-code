type T = (Int, Int, Int)

w :: [T]
w = [(8, 4, 0), (10, 5, 0), (25, 6, 0), (40, 7, 0), (74, 8, 0)]

a :: [T]
a = [(13, 0, 1), (31, 0, 2), (53, 0, 3), (75, 0, 4), (102, 0, 5)]

r :: [T]
r = [(25, 1, 0), (50, 2, 0), (100, 3, 0), (20, 0, 1), (40, 0, 2), (80, 0, 3)]

empty :: T
empty = (0, 0, 0)

kits :: [[T]]
kits = (filter notSameRing . sequence) [w, empty : a, empty : r, empty : r]
  where
    notSameRing [w, a, (_, x1, y1), (_, x2, y2)] = not (x1 == x2 && y1 == y2)

computeStrategy :: [T] -> (Int, (Int, Int))
computeStrategy kit = (tg, (tw, ta))
  where
    tg = sum (map (\(i, _, _) -> i) kit)
    tw = sum (map (\(_, i, _) -> i) kit)
    ta = sum (map (\(_, _, i) -> i) kit)

fight' :: Int -> Int -> Int -> Int
fight' hp a w = if r == 0 then q else q + 1
  where
    (q, r) = divMod hp (max (w - a) 1)

fight :: (Int, Int, Int) -> (Int, Int) -> Bool
fight (bhp, bw, ba) (w, a) = fight' bhp ba w <= fight' 100 a bw

logic :: String -> Int
logic ts = (maximum . map fst . filter (not . bossFight . snd) . map computeStrategy) kits
  where
    bossFight = fight (parse (map words (lines ts)))
    parse [[_, _, a], [_, b], [_, c]] = (read a, read b, read c)

main :: IO ()
main = getContents >>= print . logic
