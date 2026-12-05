solve :: [String] -> Int
solve = length

main :: IO ()
main = getContents >>= print . solve . lines
