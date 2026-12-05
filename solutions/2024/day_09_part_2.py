import sys

data = sys.stdin.read()

memory = data.strip()

assert len(memory) % 2 == 1


free_spaces = []


idx = 0
block_idx = 0
is_file = True
block_location = {}
file_id = 0
while idx < len(memory):
    next_block_idx = block_idx + int(memory[idx])
    if not is_file:
        free_spaces.append((block_idx, next_block_idx - 1))
    else:
        block_location[file_id] = block_idx
        file_id += 1

    block_idx = next_block_idx
    is_file = not is_file
    idx += 1


last_block = len(memory) - 1
n_of_files = len(memory) // 2 + 1

res = 0
for file_id in reversed(range(n_of_files)):
    memory_size = int(memory[file_id * 2])
    blocK_location = block_location[file_id]

    new_location_start = blocK_location
    for free_space_idx, (free_space_s, free_space_e) in enumerate(free_spaces):
        space_size = free_space_e - free_space_s + 1
        if space_size < memory_size:
            continue
        if free_space_e < blocK_location:
            new_location_start = free_space_s
            free_spaces[free_space_idx] = (free_space_s + memory_size, free_space_e)
            break
    sum_idx = sum(range(new_location_start, new_location_start + memory_size))
    res += file_id * sum_idx


print(res)
