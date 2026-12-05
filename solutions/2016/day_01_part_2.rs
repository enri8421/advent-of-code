use std::collections::HashSet;
use std::io::{read_to_string, stdin};

fn part2(content: &str) -> i32 {
    let mut dir: i32 = 0; // north/up: 0, east/right: 1, south/down: 2, west/left: 3
    let mut x: i32 = 0; // left(west) is negative, right(east) is positive
    let mut y: i32 = 0; // down(south) is negative, up(north) is positive

    let mut locations: HashSet<(i32, i32)> = HashSet::new();
    locations.insert((x, y));

    'outer: for part in content.trim().split(", ") {
        let mut chars = part.chars();

        dir += if chars.next().expect("invalid") == 'L' {
            -1
        } else {
            1
        };
        dir = dir.rem_euclid(4);

        let dist: String = chars.collect();
        let dist: i32 = dist.parse().expect("invalid");
        for _ in 0..dist {
            x += if dir == 1 {
                1
            } else if dir == 3 {
                -1
            } else {
                0
            };
            y += if dir == 0 {
                1
            } else if dir == 2 {
                -1
            } else {
                0
            };
            if locations.contains(&(x, y)) {
                break 'outer;
            }
            locations.insert((x, y));
        }
    }
    x.abs() + y.abs()
}

fn main() {
    let input = read_to_string(stdin()).unwrap();
    println!("{}", part2(&input));
}
