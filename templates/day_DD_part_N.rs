use std::io::{read_to_string, stdin};

fn solve(input: &str) -> usize {
    input.lines().count()
}

fn main() {
    let input = read_to_string(stdin()).unwrap();
    println!("{}", solve(&input));
}
