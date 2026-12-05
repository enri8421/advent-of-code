use std::io::{read_to_string, stdin};

fn part1(content: &str) -> String {
    let mut s: String = String::new();

    let mut x: i32 = 1;
    let mut y: i32 = 1;
    for line in content.lines() {
        for char in line.chars() {
            x += if char == 'L' {
                -1
            } else if char == 'R' {
                1
            } else {
                0
            };
            y += if char == 'U' {
                -1
            } else if char == 'D' {
                1
            } else {
                0
            };
            x = x.clamp(0, 2);
            y = y.clamp(0, 2);
        }
        s.push((b'0' + ((y * 3 + x + 1) as u8)) as char);
    }
    s
}

fn main() {
    let input = read_to_string(stdin()).unwrap();
    println!("{}", part1(&input));
}
