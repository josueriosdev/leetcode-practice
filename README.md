# LeetCode practice

Interview practice you open in Cursor and run from the terminal. There are
two kinds of problems, and every one has tests.

- **LeetCode problems** live in `problems/`, grouped by topic and picked by
  how often 54 companies ask them.
- **Practical problems** live in `practical/`. You build a small working
  system in levels, the way recent interviews run them.

Nothing in the repo gives away an answer. Stubs are bare, and hints point to
tools and questions to ask, never to the solution.

## Start here

```bash
cd ~/projects/leetcode-practice
./lc.py              # home screen: your progress and what to do next
./lc.py next         # shows the suggested problem and its files
```

1. Follow the [20-day plan](docs/study-plan.md), or take the problem `./lc.py next` suggests.
2. Read its `README.md`, write your code in `solution.py` and run its tests.
3. Read the failure, fix it and run again. Write what you learned under Notes in its README.

Requires Python 3.10+ and pytest. No other dependencies.

## Where to find things

| I want to... | Go to |
|---|---|
| see my progress | `./lc.py` (or `./lc.py status`, `./lc.py practical`) |
| learn the habits for build-it rounds | [docs/practical-rounds.md](docs/practical-rounds.md) |
| look up a pattern or a code template | [docs/templates.md](docs/templates.md) |
| follow a day-by-day plan | [docs/study-plan.md](docs/study-plan.md) (20 days) |
| add a LeetCode or practical problem | [docs/adding-problems.md](docs/adding-problems.md) |
| write down a question or a mistake | [NOTES.md](NOTES.md) |
| write notes on one problem | that problem's `README.md`, under "Notes" |

## Commands

| Command | What it does |
|---|---|
| `./lc.py` | home screen, with progress for both kinds of problems and a suggestion |
| `./lc.py next` | the first unsolved LeetCode problem in index order |
| `./lc.py test 78` | run one LeetCode problem by number (`-x` and other pytest flags work) |
| `./lc.py test graphs` | run a whole section |
| `./lc.py status` | pass/fail table for every LeetCode problem |
| `./lc.py practical` | every practical problem and the level you are on |
| `./lc.py practical in_memory_db` | run levels in order, stop at the first failing one |
| `./lc.py practical in_memory_db 3` | run just level 3 |
| `./lc.py add <url or slug> -s <section>` | add a LeetCode problem (question, diagrams, stub, test file) |
| `./lc.py reset 78` or `./lc.py reset maze_solver` | put a problem back to its starting code (asks first) |
| `./lc.py index` | rebuild the index below |

Cursor's test panel also finds every test.

## Layout

```
leetcode-practice/
├── README.md            this page
├── NOTES.md             your questions, mistakes and interview log
├── lc.py                the runner
├── docs/                templates, practical-round habits, 20-day plan, adding problems
├── .vscode/             Cursor settings: hides the .start/ copies and caches, sets up the test panel
├── common/              helpers the tests use (trees, graphs, loading solutions)
├── problems/<section>/<number>_<name>/
│   ├── README.md        the question, diagrams, your notes
│   ├── solution.py      LeetCode's stub
│   ├── test_solution.py
│   └── .start/          the original stub, for ./lc.py reset
└── practical/<name>/
    ├── README.md        the task, where it's asked, hints, resources, notes, follow-ups
    ├── solution.py      a stub you fill in (maze_solver gives you a maze/ codebase instead)
    ├── levels/          level_1.md, level_2.md, ... open one at a time
    ├── tests/           test_level_1.py, ...
    └── .start/          the original code, for ./lc.py reset
```

## Index

<!-- INDEX:START -->
75 LeetCode problems. The Companies column shows how many of the 54 tracked companies ask each one (LeetCode company tags, October 2026), and each section lists the most asked first.

### Arrays, hashing and matrix

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 56 | [Merge Intervals](problems/arrays_hashing/0056_merge_intervals/README.md) | Medium | 36 | [code](problems/arrays_hashing/0056_merge_intervals/solution.py) |
| 347 | [Top K Frequent Elements](problems/arrays_hashing/0347_top_k_frequent_elements/README.md) | Medium | 23 | [code](problems/arrays_hashing/0347_top_k_frequent_elements/solution.py) |
| 49 | [Group Anagrams](problems/arrays_hashing/0049_group_anagrams/README.md) | Medium | 20 | [code](problems/arrays_hashing/0049_group_anagrams/solution.py) |
| 54 | [Spiral Matrix](problems/arrays_hashing/0054_spiral_matrix/README.md) | Medium | 17 | [code](problems/arrays_hashing/0054_spiral_matrix/solution.py) |
| 48 | [Rotate Image](problems/arrays_hashing/0048_rotate_image/README.md) | Medium | 16 | [code](problems/arrays_hashing/0048_rotate_image/solution.py) |
| 128 | [Longest Consecutive Sequence](problems/arrays_hashing/0128_longest_consecutive_sequence/README.md) | Medium | 16 | [code](problems/arrays_hashing/0128_longest_consecutive_sequence/solution.py) |

### Two pointers

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 42 | [Trapping Rain Water](problems/two_pointers/0042_trapping_rain_water/README.md) | Hard | 23 | [code](problems/two_pointers/0042_trapping_rain_water/solution.py) |
| 11 | [Container With Most Water](problems/two_pointers/0011_container_with_most_water/README.md) | Medium | 18 | [code](problems/two_pointers/0011_container_with_most_water/solution.py) |
| 15 | [3Sum](problems/two_pointers/0015_3sum/README.md) | Medium | 18 | [code](problems/two_pointers/0015_3sum/solution.py) |
| 75 | [Sort Colors](problems/two_pointers/0075_sort_colors/README.md) | Medium | 15 | [code](problems/two_pointers/0075_sort_colors/solution.py) |
| 31 | [Next Permutation](problems/two_pointers/0031_next_permutation/README.md) | Medium | 14 | [code](problems/two_pointers/0031_next_permutation/solution.py) |

### Sliding window

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 3 | [Longest Substring Without Repeating Characters](problems/sliding_window/0003_longest_substring_without_repeating_characters/README.md) | Medium | 26 | [code](problems/sliding_window/0003_longest_substring_without_repeating_characters/solution.py) |
| 239 | [Sliding Window Maximum](problems/sliding_window/0239_sliding_window_maximum/README.md) | Hard | 17 | [code](problems/sliding_window/0239_sliding_window_maximum/solution.py) |
| 76 | [Minimum Window Substring](problems/sliding_window/0076_minimum_window_substring/README.md) | Hard | 13 | [code](problems/sliding_window/0076_minimum_window_substring/solution.py) |
| 1438 | [Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit](problems/sliding_window/1438_longest_continuous_subarray_with_absolute_diff_less_than_or_equal_to_limit/README.md) | Medium | 5 | [code](problems/sliding_window/1438_longest_continuous_subarray_with_absolute_diff_less_than_or_equal_to_limit/solution.py) |

### Prefix sums and hashing

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 560 | [Subarray Sum Equals K](problems/prefix_sums/0560_subarray_sum_equals_k/README.md) | Medium | 17 | [code](problems/prefix_sums/0560_subarray_sum_equals_k/solution.py) |
| 238 | [Product of Array Except Self](problems/prefix_sums/0238_product_of_array_except_self/README.md) | Medium | 13 | [code](problems/prefix_sums/0238_product_of_array_except_self/solution.py) |
| 974 | [Subarray Sums Divisible by K](problems/prefix_sums/0974_subarray_sums_divisible_by_k/README.md) | Medium | 5 | [code](problems/prefix_sums/0974_subarray_sums_divisible_by_k/solution.py) |

### Stack

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 735 | [Asteroid Collision](problems/stack/0735_asteroid_collision/README.md) | Medium | 15 | [code](problems/stack/0735_asteroid_collision/solution.py) |
| 155 | [Min Stack](problems/stack/0155_min_stack/README.md) | Medium | 14 | [code](problems/stack/0155_min_stack/solution.py) |
| 227 | [Basic Calculator II](problems/stack/0227_basic_calculator_ii/README.md) | Medium | 14 | [code](problems/stack/0227_basic_calculator_ii/solution.py) |
| 71 | [Simplify Path](problems/stack/0071_simplify_path/README.md) | Medium | 12 | [code](problems/stack/0071_simplify_path/solution.py) |
| 394 | [Decode String](problems/stack/0394_decode_string/README.md) | Medium | 12 | [code](problems/stack/0394_decode_string/solution.py) |

### Monotonic stack

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 907 | [Sum of Subarray Minimums](problems/monotonic_stack/0907_sum_of_subarray_minimums/README.md) | Medium | 4 | [code](problems/monotonic_stack/0907_sum_of_subarray_minimums/solution.py) |

### Binary search

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 4 | [Median of Two Sorted Arrays](problems/binary_search/0004_median_of_two_sorted_arrays/README.md) | Hard | 16 | [code](problems/binary_search/0004_median_of_two_sorted_arrays/solution.py) |
| 33 | [Search in Rotated Sorted Array](problems/binary_search/0033_search_in_rotated_sorted_array/README.md) | Medium | 16 | [code](problems/binary_search/0033_search_in_rotated_sorted_array/solution.py) |
| 875 | [Koko Eating Bananas](problems/binary_search/0875_koko_eating_bananas/README.md) | Medium | 16 | [code](problems/binary_search/0875_koko_eating_bananas/solution.py) |
| 162 | [Find Peak Element](problems/binary_search/0162_find_peak_element/README.md) | Medium | 15 | [code](problems/binary_search/0162_find_peak_element/solution.py) |
| 34 | [Find First and Last Position of Element in Sorted Array](problems/binary_search/0034_find_first_and_last_position_of_element_in_sorted_array/README.md) | Medium | 14 | [code](problems/binary_search/0034_find_first_and_last_position_of_element_in_sorted_array/solution.py) |
| 1011 | [Capacity To Ship Packages Within D Days](problems/binary_search/1011_capacity_to_ship_packages_within_d_days/README.md) | Medium | 7 | [code](problems/binary_search/1011_capacity_to_ship_packages_within_d_days/solution.py) |

### Linked lists

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 23 | [Merge k Sorted Lists](problems/linked_list/0023_merge_k_sorted_lists/README.md) | Hard | 22 | [code](problems/linked_list/0023_merge_k_sorted_lists/solution.py) |
| 2 | [Add Two Numbers](problems/linked_list/0002_add_two_numbers/README.md) | Medium | 15 | [code](problems/linked_list/0002_add_two_numbers/solution.py) |

### Trees

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 124 | [Binary Tree Maximum Path Sum](problems/trees/0124_binary_tree_maximum_path_sum/README.md) | Hard | 15 | [code](problems/trees/0124_binary_tree_maximum_path_sum/solution.py) |
| 297 | [Serialize and Deserialize Binary Tree](problems/trees/0297_serialize_and_deserialize_binary_tree/README.md) | Hard | 13 | [code](problems/trees/0297_serialize_and_deserialize_binary_tree/solution.py) |
| 98 | [Validate Binary Search Tree](problems/trees/0098_validate_binary_search_tree/README.md) | Medium | 10 | [code](problems/trees/0098_validate_binary_search_tree/solution.py) |
| 236 | [Lowest Common Ancestor of a Binary Tree](problems/trees/0236_lowest_common_ancestor_of_a_binary_tree/README.md) | Medium | 9 | [code](problems/trees/0236_lowest_common_ancestor_of_a_binary_tree/solution.py) |

### Tries

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 648 | [Replace Words](problems/tries/0648_replace_words/README.md) | Medium | 1 | [code](problems/tries/0648_replace_words/solution.py) |

### Heaps

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 295 | [Find Median from Data Stream](problems/heaps/0295_find_median_from_data_stream/README.md) | Hard | 15 | [code](problems/heaps/0295_find_median_from_data_stream/solution.py) |
| 215 | [Kth Largest Element in an Array](problems/heaps/0215_kth_largest_element_in_an_array/README.md) | Medium | 14 | [code](problems/heaps/0215_kth_largest_element_in_an_array/solution.py) |
| 1642 | [Furthest Building You Can Reach](problems/heaps/1642_furthest_building_you_can_reach/README.md) | Medium | 1 | [code](problems/heaps/1642_furthest_building_you_can_reach/solution.py) |

### Backtracking

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 17 | [Letter Combinations of a Phone Number](problems/backtracking/0017_letter_combinations_of_a_phone_number/README.md) | Medium | 18 | [code](problems/backtracking/0017_letter_combinations_of_a_phone_number/solution.py) |
| 22 | [Generate Parentheses](problems/backtracking/0022_generate_parentheses/README.md) | Medium | 14 | [code](problems/backtracking/0022_generate_parentheses/solution.py) |
| 39 | [Combination Sum](problems/backtracking/0039_combination_sum/README.md) | Medium | 14 | [code](problems/backtracking/0039_combination_sum/solution.py) |
| 79 | [Word Search](problems/backtracking/0079_word_search/README.md) | Medium | 14 | [code](problems/backtracking/0079_word_search/solution.py) |
| 78 | [Subsets](problems/backtracking/0078_subsets/README.md) | Medium | 7 | [code](problems/backtracking/0078_subsets/solution.py) |
| 131 | [Palindrome Partitioning](problems/backtracking/0131_palindrome_partitioning/README.md) | Medium | 7 | [code](problems/backtracking/0131_palindrome_partitioning/solution.py) |

### Graphs

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 200 | [Number of Islands](problems/graphs/0200_number_of_islands/README.md) | Medium | 32 | [code](problems/graphs/0200_number_of_islands/solution.py) |
| 994 | [Rotting Oranges](problems/graphs/0994_rotting_oranges/README.md) | Medium | 23 | [code](problems/graphs/0994_rotting_oranges/solution.py) |
| 207 | [Course Schedule](problems/graphs/0207_course_schedule/README.md) | Medium | 21 | [code](problems/graphs/0207_course_schedule/solution.py) |
| 210 | [Course Schedule II](problems/graphs/0210_course_schedule_ii/README.md) | Medium | 21 | [code](problems/graphs/0210_course_schedule_ii/solution.py) |
| 127 | [Word Ladder](problems/graphs/0127_word_ladder/README.md) | Hard | 16 | [code](problems/graphs/0127_word_ladder/solution.py) |
| 133 | [Clone Graph](problems/graphs/0133_clone_graph/README.md) | Medium | 7 | [code](problems/graphs/0133_clone_graph/solution.py) |
| 310 | [Minimum Height Trees](problems/graphs/0310_minimum_height_trees/README.md) | Medium | 2 | [code](problems/graphs/0310_minimum_height_trees/solution.py) |

### Union-Find

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 721 | [Accounts Merge](problems/union_find/0721_accounts_merge/README.md) | Medium | 11 | [code](problems/union_find/0721_accounts_merge/solution.py) |
| 684 | [Redundant Connection](problems/union_find/0684_redundant_connection/README.md) | Medium | 4 | [code](problems/union_find/0684_redundant_connection/solution.py) |
| 1584 | [Min Cost to Connect All Points](problems/union_find/1584_min_cost_to_connect_all_points/README.md) | Medium | 3 | [code](problems/union_find/1584_min_cost_to_connect_all_points/solution.py) |

### Shortest paths

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 787 | [Cheapest Flights Within K Stops](problems/shortest_path/0787_cheapest_flights_within_k_stops/README.md) | Medium | 12 | [code](problems/shortest_path/0787_cheapest_flights_within_k_stops/solution.py) |
| 743 | [Network Delay Time](problems/shortest_path/0743_network_delay_time/README.md) | Medium | 4 | [code](problems/shortest_path/0743_network_delay_time/solution.py) |

### Intervals

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 2406 | [Divide Intervals Into Minimum Number of Groups](problems/intervals/2406_divide_intervals_into_minimum_number_of_groups/README.md) | Medium | 1 | [code](problems/intervals/2406_divide_intervals_into_minimum_number_of_groups/solution.py) |

### Greedy

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 55 | [Jump Game](problems/greedy/0055_jump_game/README.md) | Medium | 14 | [code](problems/greedy/0055_jump_game/solution.py) |
| 134 | [Gas Station](problems/greedy/0134_gas_station/README.md) | Medium | 10 | [code](problems/greedy/0134_gas_station/solution.py) |

### Dynamic programming

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 5 | [Longest Palindromic Substring](problems/dp/0005_longest_palindromic_substring/README.md) | Medium | 18 | [code](problems/dp/0005_longest_palindromic_substring/solution.py) |
| 53 | [Maximum Subarray](problems/dp/0053_maximum_subarray/README.md) | Medium | 17 | [code](problems/dp/0053_maximum_subarray/solution.py) |
| 198 | [House Robber](problems/dp/0198_house_robber/README.md) | Medium | 16 | [code](problems/dp/0198_house_robber/solution.py) |
| 322 | [Coin Change](problems/dp/0322_coin_change/README.md) | Medium | 16 | [code](problems/dp/0322_coin_change/solution.py) |
| 300 | [Longest Increasing Subsequence](problems/dp/0300_longest_increasing_subsequence/README.md) | Medium | 12 | [code](problems/dp/0300_longest_increasing_subsequence/solution.py) |
| 1143 | [Longest Common Subsequence](problems/dp/1143_longest_common_subsequence/README.md) | Medium | 11 | [code](problems/dp/1143_longest_common_subsequence/solution.py) |

### Bit manipulation

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 137 | [Single Number II](problems/bit_manipulation/0137_single_number_ii/README.md) | Medium | 4 | [code](problems/bit_manipulation/0137_single_number_ii/solution.py) |

### Design data structures

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 981 | [Time Based Key-Value Store](problems/design/0981_time_based_key_value_store/README.md) | Medium | 16 | [code](problems/design/0981_time_based_key_value_store/solution.py) |
| 460 | [LFU Cache](problems/design/0460_lfu_cache/README.md) | Hard | 15 | [code](problems/design/0460_lfu_cache/solution.py) |
| 380 | [Insert Delete GetRandom O(1)](problems/design/0380_insert_delete_getrandom_o1/README.md) | Medium | 14 | [code](problems/design/0380_insert_delete_getrandom_o1/solution.py) |
| 622 | [Design Circular Queue](problems/design/0622_design_circular_queue/README.md) | Medium | 12 | [code](problems/design/0622_design_circular_queue/solution.py) |
| 2502 | [Design Memory Allocator](problems/design/2502_design_memory_allocator/README.md) | Medium | 11 | [code](problems/design/2502_design_memory_allocator/solution.py) |
| 528 | [Random Pick with Weight](problems/design/0528_random_pick_with_weight/README.md) | Medium | 10 | [code](problems/design/0528_random_pick_with_weight/solution.py) |
| 2043 | [Simple Bank System](problems/design/2043_simple_bank_system/README.md) | Medium | 7 | [code](problems/design/2043_simple_bank_system/solution.py) |

### Practical (build it)

| Problem | Reported at | Years | Level seen | Time |
|---|---|---|---|---|
| [Banking system](practical/banking_system/README.md) | Anthropic, Coinbase, Airbnb and Ramp | 2025 to 2026 | New grad to senior | About 60 minutes |
| [Cloud file storage](practical/cloud_storage/README.md) | Anthropic, Ramp and Meta | 2025 to 2026 | New grad to senior | About 50 minutes |
| [Currency converter](practical/currency_converter/README.md) | Stripe | 2025 to 2026 | Not stated in any report | About 45 minutes |
| [Elevator system](practical/elevator/README.md) | Microsoft, also Adobe, Box and Agoda | June 2024 to November 2025 | Mid-level | About 60 minutes |
| [In-memory database](practical/in_memory_db/README.md) | Anthropic, Coinbase, Meta, Ramp, The Trade Desk and OpenAI | 2024 to 2026 | New grad to senior | About 50 minutes |
| [Job scheduler](practical/job_scheduler/README.md) | OpenAI, Rubrik and PhonePe, from candidate reports | 2025 to Oct 2026 | One intern report with a simpler scheduler, mid-level at Rubrik and senior at PhonePe | About 60 minutes |
| [LRU cache](practical/lru_cache/README.md) | Anthropic | 2025 to 2026 | Mixed | About 55 minutes |
| [Maze solver](practical/maze_solver/README.md) | Meta | October 2025 to December 2026 | Mostly E4 to E7, plus one new-grad report | About 60 minutes |
| [Parking lot](practical/parking_lot/README.md) | One of the most common object-oriented interview problems across prep guides | 2025 to Feb 2026 | Mid-level | About 45 minutes |
| [Rate limiter](practical/rate_limiter/README.md) | Stripe | 2025 to 2026 | Mostly mid-level | About 50 minutes |
| [Resumable iterator](practical/resumable_iterator/README.md) | OpenAI | Oct 2024 to 2026 | Not stated in any report | About 50 minutes |
| [Spreadsheet](practical/spreadsheet/README.md) | OpenAI | 2025 to 2026 | Not stated in any report | About 55 minutes |
| [Stack trace events](practical/stack_trace_events/README.md) | Anthropic, from candidate reports | About 2024 to Sep 2026 | Software Engineer and ML Engineer roles | About 40 minutes |
| [Web crawler](practical/web_crawler/README.md) | Anthropic, OpenAI | 2025 to 2026 | Not stated in any report | About 50 minutes |

<!-- INDEX:END -->
