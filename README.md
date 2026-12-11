# LeetCode practice

This repo is interview practice that you open in Cursor and run from the
terminal. It has two kinds of problems, and every problem has tests.

- **LeetCode problems** live in `problems/`, one folder per problem number.
  They were picked by how often 54 companies ask them.
- **Practical problems** live in `practical/`. You build a small working
  system in levels, the way recent interviews run them.

Nothing in the repo tells you which technique a problem needs, because
spotting it is half the work. Stubs are bare and problems are not grouped by
topic. When you are stuck, `./lc.py hint <problem>` shows one hint at a time,
and no hint names the technique.

## Start here

```bash
cd ~/projects/leetcode-practice
./lc.py              # home screen: your progress and what to do next
./lc.py next         # your day in the study plan and the next problem in it
```

1. Follow the [20-day plan](docs/study-plan.md). `./lc.py next` shows which day you are on and the next problem.
2. Read its `README.md`, write your code in `solution.py` and run its tests. If you are stuck, run `./lc.py hint <number>`.
3. Read the failure, fix it and run again. Write what you learned under Notes in its README.

Requires Python 3.10+ and pytest. No other dependencies.

## Where to find things

| I want to... | Go to |
|---|---|
| see my progress | `./lc.py` (or `./lc.py status`, `./lc.py practical`) |
| see which days I practiced | `./lc.py calendar` or `./lc.py history` |
| learn the habits for build-it rounds | [docs/practical-rounds.md](docs/practical-rounds.md) |
| get unstuck on a problem | `./lc.py hint 78` or `./lc.py hint maze_solver` |
| learn a technique, with diagrams | [docs/learn/](docs/learn/README.md) |
| look up a code template | [docs/templates.md](docs/templates.md) |
| follow a day-by-day plan | [docs/study-plan.md](docs/study-plan.md) (20 days) |
| add a LeetCode or practical problem | [docs/adding-problems.md](docs/adding-problems.md) |
| write down a question or a mistake | [NOTES.md](NOTES.md) |
| write notes on one problem | that problem's `README.md`, under "Notes" |

## Commands

| Command | What it does |
|---|---|
| `./lc.py` | home screen, with progress for both kinds of problems and a suggestion |
| `./lc.py next` | the next unfinished problem in the study plan, with the rest of that day |
| `./lc.py test 78` | run one LeetCode problem by number (`-x` and other pytest flags work) |
| `./lc.py test` | run every test |
| `./lc.py status` | pass/fail table for every LeetCode problem |
| `./lc.py practical` | every practical problem and the level you are on |
| `./lc.py practical in_memory_db` | run levels in order, stop at the first failing one |
| `./lc.py practical in_memory_db 3` | run just level 3 |
| `./lc.py hint 78` or `./lc.py hint maze_solver` | the next hint, one at a time (practical hints follow your level) |
| `./lc.py add <url or slug>` | add a LeetCode problem (question, diagrams, stub, test file) |
| `./lc.py reset 78` or `./lc.py reset maze_solver` | put a problem back to its starting code and hide its hints again (asks first) |
| `./lc.py index` | rebuild the index below |
| `./lc.py calendar` | a grid of the past 30 days, one box per day, darker green on busier days |
| `./lc.py history` or `./lc.py history 49` | each day you practiced, newest first, with what you solved and worked on |

Cursor's test panel also finds every test.

## Layout

```
leetcode-practice/
├── README.md            this page
├── NOTES.md             your questions, mistakes and interview log
├── lc.py                the runner
├── conftest.py          saves each test run to .history.json, for the calendar and history
├── docs/                algorithms guide (learn/), templates, practical-round habits, 20-day plan, adding problems
├── .vscode/             Cursor settings: hides the .start/ copies, hint files and caches, sets up the test panel
├── common/              helpers the tests use (trees, graphs, loading solutions)
├── problems/<number>_<name>/
│   ├── README.md        the question, diagrams, your notes
│   ├── solution.py      LeetCode's stub
│   ├── test_solution.py
│   ├── .hints.md        hints for ./lc.py hint (hidden in Cursor, don't open it)
│   └── .start/          the original stub, for ./lc.py reset
└── practical/<name>/
    ├── README.md        the task, where it's asked, tips, resources, notes
    ├── solution.py      a stub you fill in (maze_solver gives you a maze/ codebase instead)
    ├── levels/          level_1.md, level_2.md, ... open one at a time
    ├── tests/           test_level_1.py, ...
    ├── .hints.md        hints per level, for ./lc.py hint (hidden in Cursor)
    ├── .after.md        topics, reading and follow-ups, shown once every level passes (hidden)
    └── .start/          the original code, for ./lc.py reset
```

## Index

<!-- INDEX:START -->
75 LeetCode problems, most asked first. The Companies column shows how many of the 54 tracked companies ask each one (LeetCode company tags, October 2026).

### LeetCode

| # | Problem | Difficulty | Companies | |
|---|---|---|---|---|
| 56 | [Merge Intervals](problems/0056_merge_intervals/README.md) | Medium | 36 | [code](problems/0056_merge_intervals/solution.py) |
| 200 | [Number of Islands](problems/0200_number_of_islands/README.md) | Medium | 32 | [code](problems/0200_number_of_islands/solution.py) |
| 3 | [Longest Substring Without Repeating Characters](problems/0003_longest_substring_without_repeating_characters/README.md) | Medium | 26 | [code](problems/0003_longest_substring_without_repeating_characters/solution.py) |
| 42 | [Trapping Rain Water](problems/0042_trapping_rain_water/README.md) | Hard | 23 | [code](problems/0042_trapping_rain_water/solution.py) |
| 347 | [Top K Frequent Elements](problems/0347_top_k_frequent_elements/README.md) | Medium | 23 | [code](problems/0347_top_k_frequent_elements/solution.py) |
| 994 | [Rotting Oranges](problems/0994_rotting_oranges/README.md) | Medium | 23 | [code](problems/0994_rotting_oranges/solution.py) |
| 23 | [Merge k Sorted Lists](problems/0023_merge_k_sorted_lists/README.md) | Hard | 22 | [code](problems/0023_merge_k_sorted_lists/solution.py) |
| 207 | [Course Schedule](problems/0207_course_schedule/README.md) | Medium | 21 | [code](problems/0207_course_schedule/solution.py) |
| 210 | [Course Schedule II](problems/0210_course_schedule_ii/README.md) | Medium | 21 | [code](problems/0210_course_schedule_ii/solution.py) |
| 49 | [Group Anagrams](problems/0049_group_anagrams/README.md) | Medium | 20 | [code](problems/0049_group_anagrams/solution.py) |
| 5 | [Longest Palindromic Substring](problems/0005_longest_palindromic_substring/README.md) | Medium | 18 | [code](problems/0005_longest_palindromic_substring/solution.py) |
| 11 | [Container With Most Water](problems/0011_container_with_most_water/README.md) | Medium | 18 | [code](problems/0011_container_with_most_water/solution.py) |
| 15 | [3Sum](problems/0015_3sum/README.md) | Medium | 18 | [code](problems/0015_3sum/solution.py) |
| 17 | [Letter Combinations of a Phone Number](problems/0017_letter_combinations_of_a_phone_number/README.md) | Medium | 18 | [code](problems/0017_letter_combinations_of_a_phone_number/solution.py) |
| 53 | [Maximum Subarray](problems/0053_maximum_subarray/README.md) | Medium | 17 | [code](problems/0053_maximum_subarray/solution.py) |
| 54 | [Spiral Matrix](problems/0054_spiral_matrix/README.md) | Medium | 17 | [code](problems/0054_spiral_matrix/solution.py) |
| 239 | [Sliding Window Maximum](problems/0239_sliding_window_maximum/README.md) | Hard | 17 | [code](problems/0239_sliding_window_maximum/solution.py) |
| 560 | [Subarray Sum Equals K](problems/0560_subarray_sum_equals_k/README.md) | Medium | 17 | [code](problems/0560_subarray_sum_equals_k/solution.py) |
| 4 | [Median of Two Sorted Arrays](problems/0004_median_of_two_sorted_arrays/README.md) | Hard | 16 | [code](problems/0004_median_of_two_sorted_arrays/solution.py) |
| 33 | [Search in Rotated Sorted Array](problems/0033_search_in_rotated_sorted_array/README.md) | Medium | 16 | [code](problems/0033_search_in_rotated_sorted_array/solution.py) |
| 48 | [Rotate Image](problems/0048_rotate_image/README.md) | Medium | 16 | [code](problems/0048_rotate_image/solution.py) |
| 127 | [Word Ladder](problems/0127_word_ladder/README.md) | Hard | 16 | [code](problems/0127_word_ladder/solution.py) |
| 128 | [Longest Consecutive Sequence](problems/0128_longest_consecutive_sequence/README.md) | Medium | 16 | [code](problems/0128_longest_consecutive_sequence/solution.py) |
| 198 | [House Robber](problems/0198_house_robber/README.md) | Medium | 16 | [code](problems/0198_house_robber/solution.py) |
| 322 | [Coin Change](problems/0322_coin_change/README.md) | Medium | 16 | [code](problems/0322_coin_change/solution.py) |
| 875 | [Koko Eating Bananas](problems/0875_koko_eating_bananas/README.md) | Medium | 16 | [code](problems/0875_koko_eating_bananas/solution.py) |
| 981 | [Time Based Key-Value Store](problems/0981_time_based_key_value_store/README.md) | Medium | 16 | [code](problems/0981_time_based_key_value_store/solution.py) |
| 2 | [Add Two Numbers](problems/0002_add_two_numbers/README.md) | Medium | 15 | [code](problems/0002_add_two_numbers/solution.py) |
| 75 | [Sort Colors](problems/0075_sort_colors/README.md) | Medium | 15 | [code](problems/0075_sort_colors/solution.py) |
| 124 | [Binary Tree Maximum Path Sum](problems/0124_binary_tree_maximum_path_sum/README.md) | Hard | 15 | [code](problems/0124_binary_tree_maximum_path_sum/solution.py) |
| 162 | [Find Peak Element](problems/0162_find_peak_element/README.md) | Medium | 15 | [code](problems/0162_find_peak_element/solution.py) |
| 295 | [Find Median from Data Stream](problems/0295_find_median_from_data_stream/README.md) | Hard | 15 | [code](problems/0295_find_median_from_data_stream/solution.py) |
| 460 | [LFU Cache](problems/0460_lfu_cache/README.md) | Hard | 15 | [code](problems/0460_lfu_cache/solution.py) |
| 735 | [Asteroid Collision](problems/0735_asteroid_collision/README.md) | Medium | 15 | [code](problems/0735_asteroid_collision/solution.py) |
| 22 | [Generate Parentheses](problems/0022_generate_parentheses/README.md) | Medium | 14 | [code](problems/0022_generate_parentheses/solution.py) |
| 31 | [Next Permutation](problems/0031_next_permutation/README.md) | Medium | 14 | [code](problems/0031_next_permutation/solution.py) |
| 34 | [Find First and Last Position of Element in Sorted Array](problems/0034_find_first_and_last_position_of_element_in_sorted_array/README.md) | Medium | 14 | [code](problems/0034_find_first_and_last_position_of_element_in_sorted_array/solution.py) |
| 39 | [Combination Sum](problems/0039_combination_sum/README.md) | Medium | 14 | [code](problems/0039_combination_sum/solution.py) |
| 55 | [Jump Game](problems/0055_jump_game/README.md) | Medium | 14 | [code](problems/0055_jump_game/solution.py) |
| 79 | [Word Search](problems/0079_word_search/README.md) | Medium | 14 | [code](problems/0079_word_search/solution.py) |
| 155 | [Min Stack](problems/0155_min_stack/README.md) | Medium | 14 | [code](problems/0155_min_stack/solution.py) |
| 215 | [Kth Largest Element in an Array](problems/0215_kth_largest_element_in_an_array/README.md) | Medium | 14 | [code](problems/0215_kth_largest_element_in_an_array/solution.py) |
| 227 | [Basic Calculator II](problems/0227_basic_calculator_ii/README.md) | Medium | 14 | [code](problems/0227_basic_calculator_ii/solution.py) |
| 380 | [Insert Delete GetRandom O(1)](problems/0380_insert_delete_getrandom_o1/README.md) | Medium | 14 | [code](problems/0380_insert_delete_getrandom_o1/solution.py) |
| 76 | [Minimum Window Substring](problems/0076_minimum_window_substring/README.md) | Hard | 13 | [code](problems/0076_minimum_window_substring/solution.py) |
| 238 | [Product of Array Except Self](problems/0238_product_of_array_except_self/README.md) | Medium | 13 | [code](problems/0238_product_of_array_except_self/solution.py) |
| 297 | [Serialize and Deserialize Binary Tree](problems/0297_serialize_and_deserialize_binary_tree/README.md) | Hard | 13 | [code](problems/0297_serialize_and_deserialize_binary_tree/solution.py) |
| 71 | [Simplify Path](problems/0071_simplify_path/README.md) | Medium | 12 | [code](problems/0071_simplify_path/solution.py) |
| 300 | [Longest Increasing Subsequence](problems/0300_longest_increasing_subsequence/README.md) | Medium | 12 | [code](problems/0300_longest_increasing_subsequence/solution.py) |
| 394 | [Decode String](problems/0394_decode_string/README.md) | Medium | 12 | [code](problems/0394_decode_string/solution.py) |
| 622 | [Design Circular Queue](problems/0622_design_circular_queue/README.md) | Medium | 12 | [code](problems/0622_design_circular_queue/solution.py) |
| 787 | [Cheapest Flights Within K Stops](problems/0787_cheapest_flights_within_k_stops/README.md) | Medium | 12 | [code](problems/0787_cheapest_flights_within_k_stops/solution.py) |
| 721 | [Accounts Merge](problems/0721_accounts_merge/README.md) | Medium | 11 | [code](problems/0721_accounts_merge/solution.py) |
| 1143 | [Longest Common Subsequence](problems/1143_longest_common_subsequence/README.md) | Medium | 11 | [code](problems/1143_longest_common_subsequence/solution.py) |
| 2502 | [Design Memory Allocator](problems/2502_design_memory_allocator/README.md) | Medium | 11 | [code](problems/2502_design_memory_allocator/solution.py) |
| 98 | [Validate Binary Search Tree](problems/0098_validate_binary_search_tree/README.md) | Medium | 10 | [code](problems/0098_validate_binary_search_tree/solution.py) |
| 134 | [Gas Station](problems/0134_gas_station/README.md) | Medium | 10 | [code](problems/0134_gas_station/solution.py) |
| 528 | [Random Pick with Weight](problems/0528_random_pick_with_weight/README.md) | Medium | 10 | [code](problems/0528_random_pick_with_weight/solution.py) |
| 236 | [Lowest Common Ancestor of a Binary Tree](problems/0236_lowest_common_ancestor_of_a_binary_tree/README.md) | Medium | 9 | [code](problems/0236_lowest_common_ancestor_of_a_binary_tree/solution.py) |
| 78 | [Subsets](problems/0078_subsets/README.md) | Medium | 7 | [code](problems/0078_subsets/solution.py) |
| 131 | [Palindrome Partitioning](problems/0131_palindrome_partitioning/README.md) | Medium | 7 | [code](problems/0131_palindrome_partitioning/solution.py) |
| 133 | [Clone Graph](problems/0133_clone_graph/README.md) | Medium | 7 | [code](problems/0133_clone_graph/solution.py) |
| 1011 | [Capacity To Ship Packages Within D Days](problems/1011_capacity_to_ship_packages_within_d_days/README.md) | Medium | 7 | [code](problems/1011_capacity_to_ship_packages_within_d_days/solution.py) |
| 2043 | [Simple Bank System](problems/2043_simple_bank_system/README.md) | Medium | 7 | [code](problems/2043_simple_bank_system/solution.py) |
| 974 | [Subarray Sums Divisible by K](problems/0974_subarray_sums_divisible_by_k/README.md) | Medium | 5 | [code](problems/0974_subarray_sums_divisible_by_k/solution.py) |
| 1438 | [Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit](problems/1438_longest_continuous_subarray_with_absolute_diff_less_than_or_equal_to_limit/README.md) | Medium | 5 | [code](problems/1438_longest_continuous_subarray_with_absolute_diff_less_than_or_equal_to_limit/solution.py) |
| 137 | [Single Number II](problems/0137_single_number_ii/README.md) | Medium | 4 | [code](problems/0137_single_number_ii/solution.py) |
| 684 | [Redundant Connection](problems/0684_redundant_connection/README.md) | Medium | 4 | [code](problems/0684_redundant_connection/solution.py) |
| 743 | [Network Delay Time](problems/0743_network_delay_time/README.md) | Medium | 4 | [code](problems/0743_network_delay_time/solution.py) |
| 907 | [Sum of Subarray Minimums](problems/0907_sum_of_subarray_minimums/README.md) | Medium | 4 | [code](problems/0907_sum_of_subarray_minimums/solution.py) |
| 1584 | [Min Cost to Connect All Points](problems/1584_min_cost_to_connect_all_points/README.md) | Medium | 3 | [code](problems/1584_min_cost_to_connect_all_points/solution.py) |
| 310 | [Minimum Height Trees](problems/0310_minimum_height_trees/README.md) | Medium | 2 | [code](problems/0310_minimum_height_trees/solution.py) |
| 648 | [Replace Words](problems/0648_replace_words/README.md) | Medium | 1 | [code](problems/0648_replace_words/solution.py) |
| 1642 | [Furthest Building You Can Reach](problems/1642_furthest_building_you_can_reach/README.md) | Medium | 1 | [code](problems/1642_furthest_building_you_can_reach/solution.py) |
| 2406 | [Divide Intervals Into Minimum Number of Groups](problems/2406_divide_intervals_into_minimum_number_of_groups/README.md) | Medium | 1 | [code](problems/2406_divide_intervals_into_minimum_number_of_groups/solution.py) |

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
