use std::io::{read_to_string, stdin};

fn apply_move(pos: i32, delta: i32, other: i32) -> i32 {
    let new_pos = pos + delta;
    let min_value = (other - 2).abs();
    let max_value = 4 - (other - 2).abs();
    new_pos.clamp(min_value, max_value)
}

fn get_char(x: i32, y: i32) -> char {
    match (x, y) {
        (2, 0) => '1',

        (1, 1) => '2',
        (2, 1) => '3',
        (3, 1) => '4',

        (0, 2) => '5',
        (1, 2) => '6',
        (2, 2) => '7',
        (3, 2) => '8',
        (4, 2) => '9',

        (1, 3) => 'A',
        (2, 3) => 'B',
        (3, 3) => 'C',

        (2, 4) => 'D',

        _ => panic!("Invalid key {} {}", x, y),
    }
}

fn part2(content: &str) -> String {
    let mut s: String = String::new();

    let mut x: i32 = 0;
    let mut y: i32 = 2;
    for line in content.lines() {
        for char in line.chars() {
            let delta_x = if char == 'L' {
                -1
            } else if char == 'R' {
                1
            } else {
                0
            };
            let delta_y = if char == 'U' {
                -1
            } else if char == 'D' {
                1
            } else {
                0
            };

            if delta_x != 0 {
                x = apply_move(x, delta_x, y);
            } else {
                y = apply_move(y, delta_y, x)
            }
        }
        s.push(get_char(x, y));
    }
    s
}

fn main() {
    let input = read_to_string(stdin()).unwrap();
    println!("{}", part2(&input));
}
