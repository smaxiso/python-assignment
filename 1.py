#!/bin/python3
import sys
from typing import Iterable, Iterator, Tuple

def stepping_cycle(iterable, step):
    it = iter(iterable)
    cache = []
    done = False
    idx = 0
    pos = 0

    while True:
        if not done:
            while len(cache) <= pos:
                try:
                    cache.append(next(it))
                except StopIteration:
                    done = True
                    break
        
        if done and not cache:
            return

        if done:
            n = len(cache)
            yield (idx, 1 + (pos // n), cache[pos % n])
        else:
            yield (idx, 1, cache[pos])
            
        idx += 1
        pos += step

def stepping_cycle1(iterable, step):
    iter_obj = iter(iterable)
    cache = []
    exhausted = False
    
    idx = 0
    curr_pos = 0

    while True:
        if not exhausted:
            while len(cache) <= curr_pos:
                try:
                    cache.append(next(iter_obj))
                except StopIteration:
                    exhausted = True
                    break
        if exhausted and not cache:
            return

        if exhausted:
            n = len(cache)
            elem = cache[curr_pos % n]
            pass_num = 1 + (curr_pos // n)
        else:
            elem = cache[curr_pos]
            pass_num = 1
            
        yield (idx, pass_num, elem)
        
        idx += 1
        curr_pos += step

def stepping_cycle3(iterable, step):
    pool = list(iterable)
    n = len(pool)
    if not n:
        return

    i = 0
    pos = 0

    while True:
        p_num = 1 + (pos // n)
        elem = pool[pos % n]
        yield (i, p_num, elem)
        
        i += 1
        pos += step

def stepping_cycle2(iterable: Iterable[int], step: int) -> Iterator[Tuple[int, int, int]]:
    """
    Generator that yields tuples (idx, pass_num, elem) by cycling through 
    the iterable with a given step size.
    """
    # Materialize the iterable into a list to allow circular access and length calculation
    pool = list(iterable)
    n = len(pool)
    
    # Handle edge case for empty iterable
    if n == 0:
        return

    # current_cum_idx tracks the total 'distance' traveled from the start index 0.
    # This single counter simplifies both circular indexing and pass calculation.
    current_cum_idx = 0
    idx = 0
    
    while True:
        # 1. Calculate the current circular position
        element_index = current_cum_idx % n
        
        # 2. Calculate the pass number.
        # Integer division (//) gives the number of full wraps completed.
        # passes are 1-indexed, so we add 1.
        pass_num = 1 + (current_cum_idx // n)
        
        # 3. Get the element
        element = pool[element_index]
        
        yield (idx, pass_num, element)
        
        # 4. Update state for next iteration
        idx += 1
        current_cum_idx += step

# --- Validation Logic ---

def run_test_case(name, iterable, step, count, expected_output=None):
    print(f"\n=== {name} ===")
    print(f"Input: {iterable}, Step: {step}, Count: {count}")
    
    gen = stepping_cycle(iterable, step)
    
    print(f"{'IDX':<5} {'PASS':<5} {'ELEM':<5} | {'STATUS'}")
    print("-" * 30)
    
    for i in range(count):
        result = next(gen)
        
        status = ""
        if expected_output:
            expected = expected_output[i]
            # Comparison logic
            if result == expected:
                status = "✅ Match"
            else:
                status = f"❌ Mismatch (Exp: {expected})"
        
        print(f"{result[0]:<5} {result[1]:<5} {result[2]:<5} | {status}")

if __name__ == "__main__":
    # --- Test Case 1 ---
    # Input: [1, 2, 3]
    # Step: 1
    # Count: 7
    expected_0 = [
        (0, 1, 1),
        (1, 1, 2),
        (2, 1, 3),
        (3, 2, 1), 
        (4, 2, 2),
        (5, 2, 3),
        (6, 3, 1) 
    ]
    run_test_case("Sample Case 0", [1, 2, 3], 1, 7, expected_0)

    # --- Test Case 2 ---
    # Input: (x for x in [8, 6, 4, 2])
    # Step: 2
    # Count: 6
    # Note: The input is a generator object
    gen_input = (x for x in [8, 6, 4, 2])
    
    expected_1 = [
        (0, 1, 8),
        (1, 1, 4),
        (2, 2, 8),
        (3, 2, 4),
        (4, 3, 8),
        (5, 3, 4)
    ]
    run_test_case("Sample Case 1", gen_input, 2, 6, expected_1)