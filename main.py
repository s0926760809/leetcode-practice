import sys
from basics import *
from text_process import *
from dp import *
from twoD import *
'''
python main.py 40 -f 3
       ^^^^^^^ ^^ ^^ ^  arg variable
       ["main.py", "40", "-f", "3"] <== sys.argv
        sys.argv[0] .........

'''

#main entry-point
if __name__ == '__main__':

    testID =39
    if len(sys.argv) != 2:
        print("use default : %d" % testID)
    else:    
        testID = int(sys.argv[1])

    if testID == 0:
        entry_first_class()
    elif testID == 1:  # operators
        basic_operators()
    elif testID == 2:  #print
        basic_print_usage()
    elif testID == 3:  #list i
        basic_list_i()
    elif testID == 5:  #for loop
        basic_for_loop()
    elif testID == 6:  #range
        basic_range_usage()  #SKIP
    elif testID == 7:
        leetcode_99_multiply_table()
    elif testID == 8:  #swap , unpack
        basic_swap()
    elif testID == 9:  #bubble sort #HW0806 review
        basic_bubble_sort()
    elif testID == 10:
        basic_bubble_sort_descending()
    elif testID == 11:  #while
        basic_while_usage()
    elif testID == 12:
        leetcode_shuffle_two_lists()
    elif testID == 14:  # time complexity
        basic_time_complexity()
    elif testID == 15:  # list ii #HW0806 review
        basic_list_ii()
    elif testID == 16:
        leetcode_merge_two_sorted_lists()
    elif testID == 17:
        review_May_progress()  #HW0806 review
    elif testID == 18:  #mutable, copy
        basic_mutable_copy()
    elif testID == 19:
        basic_call_by_reference()  #call-by-reference
    elif testID == 20:
        leetcode_stock_trade_i()  # sliding window
    elif testID == 21:
        leetcode_stock_trade_iii()  # sliding window <== leetcode (hard)
    elif testID == 22:
        basic_string()  #string, ASCII, KES
    elif testID == 23:
        leetcode_alphabet_histogram()  #KES
    elif testID == 24:
        basic_dict()  #dict
    elif testID == 25:
        leetcode_two_sum()  #two-sum
    elif testID == 26:
        basic_search()  #search
    elif testID == 27:
        leetcode_lonest_substring_without_repeating()  #sliding window, LUT
    elif testID == 28:
        leetcode_roman_integer()  #LUT
    elif testID == 29:
        leetcode_integer_to_roman()  #LUT
    elif testID == 30:
        basic_string_list_conversion()
    elif testID == 31:
        basic_decimal_process()  #decimal
    elif testID == 32:
        leetcode_reverse_decimal_num()
    elif testID == 33:
        leetcode_even_odd_diff()
    elif testID == 34:
        basic_binary_process()  #binary
    elif testID == 35:
        leetcode_print_binary_digits()
    elif testID == 37:
        basic_sort() #sort
    elif testID == 38:
        basic_text_process() # file io, regular expression | RE
    elif testID == 39:
        leetcode_fibonacci_seq() #dp
    elif testID == 40:
        leetcode_function_parsing() #dp
    elif testID == 41:
        # target sum  https://leetcode.com/problems/target-sum/description/
        #    {a, b, c, d}  => target
        #    f({a, b, c, d}, target) = f({a, b, c}, target-d) + f({a, b, c}, target+d)
        
        # permutation  https://leetcode.com/problems/permutations/description/
        #   {1, 2, 3} =>  3! => 6  => {1, 2, 3}, {1, 3, 2}, {2, 1, 3}, {2, 3, 1},...
        pass
    elif testID == 42:
        leetcode_valid_sudoku() #2D
    elif testID == 43:
        leetcode_spiral_matrix() #2D
    elif testID == 44:
        #binary tree concept intro
        pass
    elif testID == 45:
        #binary tree : breadth-first : create binary tree
        pass
        


    #--- part 3/3
    # leetcode 150 - easy/medium beofre "stack"
    #     exclude random 380

    
    # (optional)------- advanced level -----
    # binary tree create - create (Breadth-first, Depth-First)
    # binary tree traversl - DFS, BFS (SKIP)
    # max heap - heapify
    # heap sort
    # quick sort <== hardware
    # merge sort
    # (only for coding interview) buffer
    # (only for coding interview) union find
    # (only for coding interview) dynamic programming (DP)

    

    else:
        print("not a supported ID" % testID)
