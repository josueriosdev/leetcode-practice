# 20-day plan

[Back to README](../README.md)

This plan is built for intern and new-grad loops, which are still mostly
LeetCode-style rounds plus an online assessment. It covers 48 of the most
asked problems in the repo, chosen so every topic appears, and four practical
problems. Plan on 90 minutes to two hours a day.

Each day mixes problems that need different techniques, the way a real
interview does, and the plan never says what a problem needs. Every fifth day
is a review day and adds at most two short problems.

| Day | LeetCode | Also |
|---|---|---|
| 1 | [49](../problems/0049_group_anagrams/README.md), [3](../problems/0003_longest_substring_without_repeating_characters/README.md), [200](../problems/0200_number_of_islands/README.md) | |
| 2 | [56](../problems/0056_merge_intervals/README.md), [155](../problems/0155_min_stack/README.md), [17](../problems/0017_letter_combinations_of_a_phone_number/README.md) | |
| 3 | [347](../problems/0347_top_k_frequent_elements/README.md), [33](../problems/0033_search_in_rotated_sorted_array/README.md), [198](../problems/0198_house_robber/README.md) | |
| 4 | [11](../problems/0011_container_with_most_water/README.md), [2](../problems/0002_add_two_numbers/README.md) | [`stack_trace_events`](../practical/stack_trace_events/README.md), 40 minutes |
| 5 | [48](../problems/0048_rotate_image/README.md), [54](../problems/0054_spiral_matrix/README.md) | Review: redo two problems you missed on days 1 to 4 |
| 6 | [128](../problems/0128_longest_consecutive_sequence/README.md), [994](../problems/0994_rotting_oranges/README.md), [735](../problems/0735_asteroid_collision/README.md), [22](../problems/0022_generate_parentheses/README.md) | |
| 7 | [238](../problems/0238_product_of_array_except_self/README.md), [875](../problems/0875_koko_eating_bananas/README.md), [236](../problems/0236_lowest_common_ancestor_of_a_binary_tree/README.md), [53](../problems/0053_maximum_subarray/README.md) | |
| 8 | [15](../problems/0015_3sum/README.md), [215](../problems/0215_kth_largest_element_in_an_array/README.md) | [`banking_system`](../practical/banking_system/README.md), timed at 90 minutes (the real CodeSignal limit) |
| 9 | [560](../problems/0560_subarray_sum_equals_k/README.md), [98](../problems/0098_validate_binary_search_tree/README.md), [39](../problems/0039_combination_sum/README.md), [394](../problems/0394_decode_string/README.md) | |
| 10 | | Review: a mock online assessment (see below) |
| 11 | [34](../problems/0034_find_first_and_last_position_of_element_in_sorted_array/README.md), [207](../problems/0207_course_schedule/README.md), [78](../problems/0078_subsets/README.md), [380](../problems/0380_insert_delete_getrandom_o1/README.md) | |
| 12 | [227](../problems/0227_basic_calculator_ii/README.md), [162](../problems/0162_find_peak_element/README.md), [322](../problems/0322_coin_change/README.md), [127](../problems/0127_word_ladder/README.md) | |
| 13 | [76](../problems/0076_minimum_window_substring/README.md), [210](../problems/0210_course_schedule_ii/README.md), [981](../problems/0981_time_based_key_value_store/README.md) | |
| 14 | [79](../problems/0079_word_search/README.md) | [`in_memory_db`](../practical/in_memory_db/README.md), timed at 90 minutes (the real CodeSignal limit) |
| 15 | | Review: redo three problems you missed on days 6 to 14 |
| 16 | [42](../problems/0042_trapping_rain_water/README.md), [300](../problems/0300_longest_increasing_subsequence/README.md), [622](../problems/0622_design_circular_queue/README.md) | |
| 17 | [1143](../problems/1143_longest_common_subsequence/README.md), [23](../problems/0023_merge_k_sorted_lists/README.md), [133](../problems/0133_clone_graph/README.md) | |
| 18 | [5](../problems/0005_longest_palindromic_substring/README.md), [124](../problems/0124_binary_tree_maximum_path_sum/README.md) | |
| 19 | [55](../problems/0055_jump_game/README.md) | [`maze_solver`](../practical/maze_solver/README.md), 60 minutes, levels 1 to 4 (working in a given codebase) |
| 20 | | Mock interview: two problems out loud, 45 minutes each, then a retro in `NOTES.md` |

## How to work a problem

1. Read the README and work out the approach before you write code. What makes
   the obvious solution slow, and what would you need to know to do better? Say
   your plan out loud.
2. Give a medium about 35 minutes. When you are stuck, run
   `./lc.py hint <number>` for one hint, then try again before taking the next.
   If the last hint is not enough, look up one explanation, close it, and write
   the solution from memory.
3. Run `./lc.py test <number> -x` and fix one failure at a time.
4. Write what tripped you up in `NOTES.md` under "Mistakes to remember". Those
   are the problems you redo on review days.

## Review days

Pick problems from your mistakes list, reset each one with
`./lc.py reset <number>`, and solve it again from a blank file without looking
at your old answer. A problem counts as learned once you solve it cold, so
anything you still miss stays on the list for the next review day.

## Mock online assessment (day 10)

Pick four mediums you have not done yet and give yourself 70 minutes for all
four. That is the format most intern and new-grad assessments use. Score
yourself by tests passed, not by problems finished.

## Practical days

Use the habits in [practical-rounds.md](practical-rounds.md). Ask your
clarifying questions first, write two or three tests of your own, and talk
through your plan. Stop at the time limit and note which level you reached.

## After the 20 days

The other 27 problems are the next set, roughly in order of how often they
are asked: [239](../problems/0239_sliding_window_maximum/README.md), [4](../problems/0004_median_of_two_sorted_arrays/README.md), [295](../problems/0295_find_median_from_data_stream/README.md), [297](../problems/0297_serialize_and_deserialize_binary_tree/README.md), [31](../problems/0031_next_permutation/README.md), [75](../problems/0075_sort_colors/README.md), [71](../problems/0071_simplify_path/README.md), [460](../problems/0460_lfu_cache/README.md), [2502](../problems/2502_design_memory_allocator/README.md), [528](../problems/0528_random_pick_with_weight/README.md), [2043](../problems/2043_simple_bank_system/README.md), [721](../problems/0721_accounts_merge/README.md), [787](../problems/0787_cheapest_flights_within_k_stops/README.md),
[1011](../problems/1011_capacity_to_ship_packages_within_d_days/README.md), [134](../problems/0134_gas_station/README.md), [1438](../problems/1438_longest_continuous_subarray_with_absolute_diff_less_than_or_equal_to_limit/README.md), [974](../problems/0974_subarray_sums_divisible_by_k/README.md), [907](../problems/0907_sum_of_subarray_minimums/README.md), [1642](../problems/1642_furthest_building_you_can_reach/README.md), [310](../problems/0310_minimum_height_trees/README.md), [684](../problems/0684_redundant_connection/README.md), [1584](../problems/1584_min_cost_to_connect_all_points/README.md), [743](../problems/0743_network_delay_time/README.md), [2406](../problems/2406_divide_intervals_into_minimum_number_of_groups/README.md), [648](../problems/0648_replace_words/README.md), [137](../problems/0137_single_number_ii/README.md), [131](../problems/0131_palindrome_partitioning/README.md).
For practical rounds, [`job_scheduler`](../practical/job_scheduler/README.md) and [`elevator`](../practical/elevator/README.md) are the next two to try.
Add more LeetCode problems with `./lc.py add` (see
[adding-problems.md](adding-problems.md)).
