computeDist :: Int -> (Int, Int, Int) -> Int
computeDist total_time (speed, fly_time, rest_time) = full_cycles_distance + extra_distance
  where
    full_cycle_time = fly_time + rest_time
    full_cycles_completed = total_time `div` full_cycle_time
    full_cycles_distance = full_cycles_completed * speed * fly_time
    extra_time = total_time - full_cycles_completed * full_cycle_time
    extra_distance = speed * min fly_time extra_time

update :: [(Int, Int, (Int, Int, Int))] -> Int -> [(Int, Int, (Int, Int, Int))]
update rs t = rs''
  where
    rs' = map (\(s, _, r) -> (s, computeDist t r, r)) rs
    m = maximum (map (\(_, d, _) -> d) rs')
    rs'' = map (\(s, d, r) -> (s + if d == m then 1 else 0, d, r)) rs'

logic :: String -> Int
logic ts = maximum (map (\(s, _, _) -> s) rs)
  where
    parse [_, _, _, a, _, _, b, _, _, _, _, _, _, c, _] = (read a, read b, read c)
    rs = scanl update (map ((0,0,) . parse . words) (lines ts)) [1 ..] !! 2503

main :: IO ()
main = getContents >>= print . logic
