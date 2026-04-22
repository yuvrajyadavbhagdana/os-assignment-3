# Page Replacement Algorithms Implementation

def fifo(pages, frames):
    memory = []
    queue = []
    faults = 0

    for page in pages:
        if page not in memory:
            faults += 1
            if len(memory) < frames:
                memory.append(page)
                queue.append(page)
            else:
                oldest = queue.pop(0)
                memory.remove(oldest)
                memory.append(page)
                queue.append(page)
        print("FIFO Memory:", memory)
    return faults


def lru(pages, frames):
    memory = []
    faults = 0

    for i in range(len(pages)):
        if pages[i] not in memory:
            faults += 1
            if len(memory) < frames:
                memory.append(pages[i])
            else:
                # find least recently used
                lru_page = memory[0]
                lru_index = i
                for m in memory:
                    if m in pages[:i]:
                        last_used = pages[:i][::-1].index(m)
                        if last_used > (i - lru_index):
                            lru_page = m
                            lru_index = i - last_used
                memory.remove(lru_page)
                memory.append(pages[i])
        print("LRU Memory:", memory)
    return faults


def optimal(pages, frames):
    memory = []
    faults = 0

    for i in range(len(pages)):
        if pages[i] not in memory:
            faults += 1
            if len(memory) < frames:
                memory.append(pages[i])
            else:
                future = pages[i+1:]
                farthest = -1
                replace_page = None

                for m in memory:
                    if m not in future:
                        replace_page = m
                        break
                    else:
                        index = future.index(m)
                        if index > farthest:
                            farthest = index
                            replace_page = m

                memory.remove(replace_page)
                memory.append(pages[i])
        print("Optimal Memory:", memory)
    return faults


def mru(pages, frames):
    memory = []
    faults = 0
    recent = []

    for page in pages:
        if page not in memory:
            faults += 1
            if len(memory) < frames:
                memory.append(page)
            else:
                # remove most recently used
                mru_page = recent[-1]
                memory.remove(mru_page)
                memory.append(page)
        if page in recent:
            recent.remove(page)
        recent.append(page)
        print("MRU Memory:", memory)
    return faults


def second_chance(pages, frames):
    memory = [-1] * frames
    ref_bit = [0] * frames
    pointer = 0
    faults = 0

    for page in pages:
        if page in memory:
            ref_bit[memory.index(page)] = 1
        else:
            faults += 1
            while ref_bit[pointer] == 1:
                ref_bit[pointer] = 0
                pointer = (pointer + 1) % frames

            memory[pointer] = page
            ref_bit[pointer] = 1
            pointer = (pointer + 1) % frames

        print("Second Chance Memory:", memory)
    return faults


# -------- MAIN PROGRAM --------
frames = int(input("Enter number of frames: "))
pages = list(map(int, input("Enter page reference string (space separated): ").split()))

print("\n--- FIFO ---")
fifo_faults = fifo(pages, frames)

print("\n--- LRU ---")
lru_faults = lru(pages, frames)

print("\n--- Optimal ---")
opt_faults = optimal(pages, frames)

print("\n--- MRU ---")
mru_faults = mru(pages, frames)

print("\n--- Second Chance ---")
sc_faults = second_chance(pages, frames)

print("\n===== RESULTS =====")
print("FIFO Faults:", fifo_faults)
print("LRU Faults:", lru_faults)
print("Optimal Faults:", opt_faults)
print("MRU Faults:", mru_faults)
print("Second Chance Faults:", sc_faults)