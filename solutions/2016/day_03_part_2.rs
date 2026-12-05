use std::io::{read_to_string, stdin};

fn is_triangle(l1: i32, l2: i32, l3: i32) -> bool {
    (l1 + l2 > l3) && (l1 + l3 > l2) && (l2 + l3 > l1)
}

fn solve(input: &str) -> i32 {
    let matrix: Vec<Vec<i32>> = input
        .lines()
        .map(|line| {
            line.split_whitespace()
                .map(|x| x.parse().unwrap())
                .collect()
        })
        .collect();

    let n = matrix.len();
    let m = matrix.first().expect("Invalid matrix").len();

    let mut result = 0;

    for i in (0..n).step_by(3) {
        for j in 0..m {
            result += is_triangle(matrix[i][j], matrix[i + 1][j], matrix[i + 2][j]) as i32;
        }
    }

    result
}

fn main() {
    let input = read_to_string(stdin()).unwrap();
    println!("{}", solve(&input));
}
