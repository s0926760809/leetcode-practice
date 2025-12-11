'''
------ Dynamic Programming ---------

4 Steps: top-down
- Implementation : backtracking

(1) Formulate the problem
    E.g.  F(N) = F(N-1) + F(N-2) + F(N-3)
          ^^^    ^^^^^    ^^^^^^   ^^^^^^
          de-rank
(2) Implement the "general"
    - Follow (1)
(3) Implemnet the "exception"
    - (base condition) Observe from (1) or (2)
(4) (optional) apply memoization to reduce time complexity
    - look-up table (dict, KES)


3 scenarios
(1) arithmetic inheritance 
    - E.g. F(n) = F(n-1) + F(n-2)
    (short cut) greedy algorithm (bottom-up)
    
(2) ordered/unordered set
    - E.g.  F(n) =  max(  F(left without nth),  F(right without nth) )
    - E.g.  F(n) =  {F0}->F(without F0, left)->F(without F0, right) <== binary tree
    (short cut) linked list
    
(3) hybrid 
    - Mix (1) and (2)
 

'''







#F(0) = 0, F(1) = 1

#------- the original implementation
# def F(k):
#     result = None
#     if k> 1:
#         result = F(k-1) + F(k-2)
#     elif k ==1:
#         result = 1
#     else:
#         result = 0
        
#     return result
    


from re import template
from typing import List


def FG(k):
    '''
    bottom-up : greedy
    
    time complexity:  O(N)
    space complexity: O(1)

    '''
    #exception (base)
    if k ==0:
        return 0
    if k == 1:
        return 1

    
    Fn1 = 1 #<== F(1)
    Fn2 = 0 #<===F(0)
    Fn =0
    for i in range( 2, k+1,1 ): #[2, 3, 4, 5, ..... k]
        Fn = Fn1 + Fn2 #<== i ==2 => F2 = F1+ F0

        # --- preparation for the next iteration
        Fn2 = Fn1 # => Fn2 => F1
        Fn1 = Fn  # => Fn1 => F2  

    
    return Fn

def F(k):
    '''
    top-down: backtracking

    time complexity:  O(2^N) => Can be further improved.
    space complexity: O(1)

    '''
    #exception (base)
    if k ==0:
        return 0
    if k == 1:
        return 1

    #general
    return F(k-1) + F(k-2)



#HW1108 : use memo to reduce time complexity

def FMemo(k, memo):
    # time complexity : O(N)
    # space complexity : O(N)
    # top-down : backtracking
    # memoization <=> caching
    #exception (base)
    if k ==0:
        return 0
    if k == 1:
        return 1

    #general
    if memo[k] != -1:
        return memo[k]

    memo[k] = FMemo(k-1,memo) + FMemo(k-2,memo)

    return memo[k]
    
    

    
def leetcode_fibonacci_seq():
    '''
    F= {0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, ......}
      F(0)F(1)........             [causal]

    F(n) = F(n-1) + F(n-2) ; F(0) = 0, F(1) = 1    
    
    '''
    '''
    Q: Given k, derive F(k)?
     k =0 => F(k) = 0
     k =3 => F(k) = 2

    Bottom-up : F(0), F(1) -> F(2) -> F(3) ..... F(k) 
                implementation : greedy algorithm
                
    Top-down  : F(k) => F(k-1), F(k-2) => F(k-2), F(k-3), F(k-3), F(k-4)... 
                base case : F(0), F(1)
                => de-rank => 降維打擊

                implementation : backtracking algorithm

    Dynamic Programming:
       : top-down -> bottom-up
     
    '''

    print("--- back tracking--")
    k = 10
    print("F(%d)= %d" % (k, F(k)))

    print("--- back tracking--v1 -- ")

    k = 10
    memo = [-1]*(k+1) # 初始化是 -1
    #   [-1, -1, -1, -1, -1........-1]
    #    0                         kth
    #    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^  k+1 
    #   [-1]+ [-1]+ .....[-1]
    print("FMemo(%d)= %d" % (k, FMemo(k, memo)))

    
    print("--- greedy--")
    k = 10
    print("F(%d)= %d" % (k, FG(k)))

    
    return 


def leetcode_function_parsing():
    '''
    f(x) = 2x -3
    g(x,y) = 2x+y-7
    h(x,y,z) = 3x-2y+ z
    
    
    h f 5 g 3 4 3
    =>
    h(f(5), g(3,4), 3) = h(7,3,3) = 18
    
    f f f 2
    => f(f(f(2))) = f(f(1)) = f(-1) = -5
    
    
    '''
    def getFunRes(s):
        #HW1129 
        # split to convert s -> list of strings
        # (1) greedy (bottom-up) (2) backtracking (top-down)
        ListOfStr = s.split() # ["h", "f", "5", "g", "3", "4", "3"]
        print(ListOfStr)
        x = parse(ListOfStr)
        return x
        # 找出計算h g f的參數的公式
        


    
    def parse(ListOfStr):
        getValue = ListOfStr.pop(0)

        if getValue == "h":
            x = parse(ListOfStr)
            y = parse(ListOfStr)
            z = parse(ListOfStr)
            return 3 * int(x)-2 * int(y)+ int(z)


        elif getValue == "g":
            x = parse(ListOfStr)
            y = parse(ListOfStr)
            return 2*int(x)+int(y)-7

        elif getValue == "f":
            x = parse(ListOfStr)
            return 2 * int(x) -3
        
        else:
           return int(getValue) 
        
           
           
        
  
 #       return -1 #TBD
    
    s = "h f 5 g 3 4 3" # => ["h", "f", "5", "g", "3", "4", "3"]
    print("%s => %d (ans 18)" % (s, getFunRes(s)))
    
    s = "f f f 2"
    print("%s => %d (ans -5)" % (s, getFunRes(s)))

'''
(1) "h"
   F(X)= h(F(), F(), F())
(2) "g"
   F(X) = g(F(), F())
(3) "f"
   F(X) = f(F())


'''