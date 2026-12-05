use std::io::{read_to_string, stdin};

fn part1(content: &str) -> i32 {
    let mut dir: i32 = 0; // north/up: 0, east/right: 1, south/down: 2, west/left: 3
    let mut x: i32 = 0; // left(west) is negative, right(east) is positive
    let mut y: i32 = 0; // down(south) is negative, up(north) is positive
    for part in content.trim().split(", ") {
        let mut chars = part.chars();

        dir += if chars.next().expect("invalid") == 'L' {
            -1
        } else {
            1
        };
        dir = dir.rem_euclid(4);

        let dist: String = chars.collect();
        let dist: i32 = dist.parse().expect("invalid");
        x += if dir == 1 {
            dist
        } else if dir == 3 {
            -dist
        } else {
            0
        };
        y += if dir == 0 {
            dist
        } else if dir == 2 {
            -dist
        } else {
            0
        };
    }
    x.abs() + y.abs()
}

fn main() {
    let input = read_to_string(stdin()).unwrap();
    println!("{}", part1(&input));
}
