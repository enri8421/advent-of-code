import sys

data = sys.stdin.read()

memory = data.strip()

assert len(memory) % 2 == 1


occupied_memory = 0
n_of_files = 0
idx = 0
while idx < len(memory):
    file_memory = int(memory[idx])
    assert file_memory > 0
    occupied_memory += file_memory
    n_of_files += 1
    idx += 2

blocks_to_move = 0
idx = 0
block_idx = 0
is_file = True
while block_idx < occupied_memory:
    if not is_file:
        blocks_to_move += min(int(memory[idx]), occupied_memory - block_idx)

    block_idx += int(memory[idx])
    is_file = not is_file
    idx += 1

curr_file = n_of_files - 1
file_to_move = len(memory) - 1
already_moved = 0

idx = 0
res = 0
file_number = 0
block_idx = 0
is_file = True
while block_idx < occupied_memory:
    end_idx = min(block_idx + int(memory[idx]), occupied_memory) - 1
    if is_file:
        idx_sum = sum(range(block_idx, end_idx + 1))
        res += idx_sum * file_number
        file_number += 1
    else:
        spaces_to_transfer = min(int(memory[idx]), occupied_memory - block_idx)
        already_transf = 0
        while already_transf != spaces_to_transfer:
            curr_file_length = int(memory[file_to_move])
            available_to_move = curr_file_length - already_moved

            to_move = min(spaces_to_transfer - already_transf, available_to_move)

            idx_sum = sum(range(block_idx + already_transf, block_idx + already_transf + to_move))
            res += curr_file * idx_sum

            already_transf += to_move
            already_moved += to_move
            if already_moved == curr_file_length:
                file_to_move -= 2
                curr_file -= 1
                already_moved = 0

    block_idx += int(memory[idx])
    is_file = not is_file
    idx += 1

print(res)
