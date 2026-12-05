mainLogic :: (Int, Int, Int) -> Int
mainLogic (speed, fly_time, rest_time) = full_cycles_distance + extra_distance
  where
    total_time = 2503
    full_cycle_time = fly_time + rest_time
    full_cycles_completed = total_time `div` full_cycle_time
    full_cycles_distance = full_cycles_completed * speed * fly_time
    extra_time = total_time - full_cycles_completed * full_cycle_time
    extra_distance = speed * min fly_time extra_time

logic :: String -> Int
logic ts = maximum (map (mainLogic . parse . words) (lines ts))
  where
    parse [_, _, _, a, _, _, b, _, _, _, _, _, _, c, _] = (read a, read b, read c)

main :: IO ()
main = getContents >>= print . logic
