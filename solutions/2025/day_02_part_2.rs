use std::collections::HashSet;
use std::io::{read_to_string, stdin};
fn solve(range: &str) -> u64 {
    let (lo, hi) = range.split_once('-').expect("invalid input");
    let a: u64 = lo.parse().expect("invalid input");
    let b: u64 = hi.parse().expect("invalid input");

    let digits = b.ilog10() + 1;

    let mut patters: HashSet<u64> = HashSet::new();

    for d in 1..=(digits / 2) {
        for r in 2..=(digits / d) {
            let m: u64 = (0..r).map(|i| 10_u64.pow(i * d)).sum();

            let l = 10_u64.pow(d - 1).max(a.div_ceil(m));
            let h = (10_u64.pow(d) - 1_u64).min(b.div_euclid(m));

            if l <= h {
                for p in l..=h {
                    patters.insert(p * m);
                }
            }
        }
    }

    patters.into_iter().sum()
}

fn main() {
    let input = read_to_string(stdin()).unwrap();
    let total: u64 = input.trim().split(',').map(solve).sum();
    println!("{total}");
}
