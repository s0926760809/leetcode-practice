'''
-- sliding window --

"head" and "tail" position (index)
- "head" : always moving
- "tail" : conditionally moving


'''

def basic_binary_process():
    print("----- basic operations v0-----")
    
    '''
    27 = 16 + 8 + 2 + 1
        2^4  2^3  2^1  2^0

       =  1 1 0 1 1
    
    get last digit (1) :  % 2 (mod)
    shift right  (1101):  // 2  
    shift left (110110):  * 2
        
    '''
    
    print("----- 2^N -----")
    '''
      
      2^1 = 2
      2^2 = 4
        3 = 8
        4 = 16
        5 = 32
        6 = 64
        7 = 128
        8 = 256
        9 = 512
       10 = 1024
    
    '''
    print("----- logic operation----")
    '''
     True and True => True
     True and False => False
     False and True => False
     False and False => False


     True or True => True
     True or False => True
     False or True = True
     False or False => False
    
    
    '''
    
    print("----- bitwise operation -----")
    '''
      1 & 1 = 1
      1 & 0 = 0    <==
      0 & 1 = 0    <==  any digit & 0 = 0
      0 & 0 = 0    <==


      1 | 1 = 1
      1 | 0 = 1  <=== any digit | 1 = 1
      0 | 1 = 1
      0 | 0 = 0
      


    
    
        7 & 2 = 2 (bit mask at bit sposition 1)
    
             111
        &    010
        ----------
             010


        17 & 6 = 0

        10001
        00110
        ------
        00000
        
        #Q: extract the last digit of N
        => N & 1



        17 | 6 = 23

        10001
        00110
        ------
        10111
    
    
    '''

    print("----- basic operations v1-----")
    '''
                           decimal      binary    
     get last digit        % 10          % 2        & 1    =>  even/odd      
     shift right           // 10        // 2        >> 1
     shift left            *10          * 2         << 1
    
    '''


    
    return 

def printBin(num):  #HW0928 : review ok
    # 26 -> 11010
    res = ""
    while num:
        if num % 2:
            res += "1"
        else:
            res += "0"
            
        num = num // 2
    res = res[::-1]
    return res

def printBinAlt(num):
    res = ""
    while num:
        if num & 1:
            res += "1"
        else:
            res += "0"

        num = num >> 1
    res = res[::-1]
    return res


    return

def leetcode_print_binary_digits():
    # 26 -> 11010

    num = 26
    print("%d->%s (11010)" % (num, printBin(num)))

    num = 26
    print("%d->%s (11010)" % (num, printBinAlt(num)))


def basic_sort():
    '''
    (list).sort(reverse = False    ,  key = None  )
                          ^^^^^       ^^^
            False: ascending           customized sorting function
            True : descending
    
    '''
    # bubble sort : O(N^2)
    # "efficient" sort : O(N logN) <== heap sort, quick sort, merge sort
    a = [3, 5, 1, 4, 2]
    a.sort()
    print(a)
    #Q: descending sort?
    a = [3, 5, 1, 4, 2]
    a.sort(reverse= True)
    print(a)
    
    print(" ---- cutomized sorting -- ")
    #Q: sort names by initial letters of names (A-Z)
    names = ["John", "Apple", "Ken", "Jason", "Christina", "Aaron"]
    #         ^       ^        ^      ^        ^            ^
    #         74      65       75     74       67           65
    def myInitLetter(x):
        return ord(x[0])

    names.sort(key= myInitLetter)
    print("name(A-Z) = %s" % str(names))

    
    #Q: sort name by length of names (long-> short)
    names = ["John", "Apple", "Ken", "Jason", "Christina", "Aaron"]
    # def myLengthletter(x):
    #     return len(x)
    
    names.sort(key= len,reverse=True)
    print(names)

    print("===")
    #Q: sort "sdata" display order by initial letters of names (A-Z) 
    sdata = {"John":90, "Apple":85, "Ken":100, "Jason":92, "Christina":65, "Aaron":88}
    #sdata.sort() #(X)
    sdata = list(sdata.items())
    print(sdata) 
    # [('John', 90), ('Apple', 85), ('Ken', 100), ('Jason', 92), ('Christina', 65), ('Aaron', 88)]
    
    def mydictLetter(t): #("Ken", 100)
        return ord(t[0][0])
    
    sdata.sort(key=mydictLetter )
    sdata= dict(sdata)
    print(sdata)


    print(" ---- lambda ----- ")
    #Q: sort names by initial letters of names (A-Z)
    names = ["John", "Apple", "Ken", "Jason", "Christina", "Aaron"]
    names.sort(key= lambda x : ord(x[0]))
    print("name(A-Z) = %s" % str(names))
    

    #Q: sort "sdata" display order by initial letters of names (A-Z) 
    sdata = {"John":90, "Apple":85, "Ken":100, "Jason":92, "Christina":65, "Aaron":88}
    sdata = list(sdata.items()) 
    sdata.sort(key= lambda x : ord(x[0][0]) ) # x .. ("Jason", 92)
    sdata= dict(sdata)
    print(sdata)
    

    #Q: sort "sdata" display order by scores (100->0)
    sdata = {"John":90, "Apple":85, "Ken":100, "Jason":92, "Christina":65, "Aaron":88}
    sdata = list(sdata.items())
    sdata.sort(key = lambda x : x[1], reverse=True)
    sdata = dict(sdata)
    print(sdata)

    print("---- tuple sorting --")
    numTuples = [(3, 5), (0, 2), (3, 1), (2, 2), (0, 0), (1, 1)]
    #Q1: sort nums by the first number in each tuple
    # =>[ (0,2),(0,0),(1,1), (2,2),(3,5),(3,1)]
    numTuples.sort(key = lambda x : x[0])    
    print(numTuples)


    #Q2: based on Q1, if the first number is the same, further sort second number
    # =>[ (0,0),(0,2),(1,1), (2,2),(3,1),(3,5)]
    numTuples = [(3, 5), (0, 2), (3, 1), (2, 2), (0, 0), (1, 1)]
    numTuples.sort()
    print(numTuples)
        

    print("---- depending sort ----")
    sdata = {"John":90, "Apple":85, "Ken":100, "Jason":92, "Christina":65, "Aaron":88}
    sdata = list(sdata.items()) 
    print(sdata)
    #Q1: sort "sdata" display order by initial letters of names (A-Z) 
    sdata.sort(key= lambda x : ord(x[0][0]) ) # x .. ("Jason", 92)
    print(sdata)

    #[('Apple', 85), ('Aaron', 88), ('Christina', 65), ('John', 90), ('Jason', 92), ('Ken', 100)]
    
    #Q2: based on Q1, if the initial letter is the same, further sort by score (100->0)
    # [('Aaron', 88), ('Apple', 85), ('Christina', 65), ('Jason', 92), ('John', 90), ('Ken', 100)]
    sdata = {"John":90, "Apple":85, "Ken":100, "Jason":92, "Christina":65, "Aaron":88}
    sdata = list(sdata.items()) 

    sdata.sort(key = lambda x : ( ord(x[0][0]), -x[1]) ) #<=== use "sign" to adjust ascend/descend
    print(sdata)
    


def basic_decimal_process():
    x = 5768

    #- get last digit => 8
    print(x % 10)
         
    #- shift right => 576
    print(x // 10)
    
    #- shift left => 57680
    print(x * 10)
    
    return


def leetcode_reverse_decimal_num():
    #Q: Given a number, reverse the digits and print out the results
    #x = 5768
    #=> 8675

    # 5768 => 8 
    # 576  => 86
    # 57   => 867
    # 5    => 8675
    # X    
    def reverseDec(x): # universal solution
        res = 0
        while x:

            mod = x % 10 #8
            res = res*10 + mod 
            
            x = x //10
        return res 

    x = 5768
    print("%d -> %d (ans: 8675)" % (x, reverseDec(x)))

    x = 231
    print("%d -> %d (ans: 132)" % (x, reverseDec(x)))

    print("----- Python specific -------")
    def reverseDecAlt(x): # universal solution
        # reversex = str(x) #  "5768"
        # res = reversex[::-1] # "8675"
        # y = int(res)
        
        return int(str(x)[::-1])
    
    x = 5768  
    print("%d -> %d (ans: 8675)" % (x, reverseDecAlt(x)))

    x = 231
    print("%d -> %d (ans: 132)" % (x, reverseDecAlt(x)))


def leetcode_even_odd_diff():
    # APCS
    def getEvenOddDiff(x):
        s = str(x)
        odd = 0
        even = 0
        for i in range(len(s)): # "5214"
            if i % 2 == 0:
                odd += int(s[i])
            else:
                even += int(s[i])
        res = odd - even
        if res < 0:
            res = -res
        
        return res
    
    num = 5214 # |(2+4) - (5+1)|= 0
    print("%d -> diff = %d (ans: 0)" % (num, getEvenOddDiff(num)))    

    num = 173 # |(1+3) - (7)|= 3
    print("%d -> diff = %d (ans: 3)" % (num, getEvenOddDiff(num)))    

    print("---- without str()---")
    def getEvenOddDiffAlt(x):
        res =0
        while x:
            res += x % 10
            x = x // 10

            res -= x % 10
            x = x // 10
            
        return res if res > 0 else -res

    num = 5214 # |(2+4) - (5+1)|= 0
    print("%d -> diff = %d (ans: 0)" % (num, getEvenOddDiffAlt(num)))    

    num = 173 # |(1+3) - (7)|= 3
    print("%d -> diff = %d (ans: 3)" % (num, getEvenOddDiffAlt(num)))    





def basic_string_list_conversion():
    s = "This is an amazingTalker class"
    #Q: => ["This", "is", "an", "amazingTaler", "class"]

    #------ split(symbol) : return a list of strings separated by the symbol
    print(s.split())
    print(s.split("a"))

    sList = s.split()
    print(sList)
    #Q: combine sList with symbol "_"
    #  "This_is_an_amazingTalker_class"

    #----- symbol.join(list of strings) : return new string
    
    sString = "_".join(sList)
    print(sString)

    #Q: Given a data path dPath, following the format
    #    "......./ user name / data file"
    dPath = "/usr/PE/Team2/John/data.txt"
    #   (1) what is the user?  => "John"
    #   (2) what is file format? => "txt"

    sList = dPath.split("/")
    username = sList[-2]
    filename = sList[-1].split(".")[-1]
    print("%s %s" %(username,filename))








def basic_search():
    #Q1 : find the repeated items in a given list, print out the results
    a = [3, 5, 0, 1, 3, 0, 2, 7, 0, 9]
    # 3
    # 0

    tab = {}  # key: number    value: show times
    # tab = { 3:2, 5:1, 0:3, 1:1, 2:1, 7:1, 9:1}
    # collection
    for i in range(len(a)):
        if a[i] not in tab:
            tab[a[i]] = 1
        else:
            tab[a[i]] += 1

    #analysis
    for key, num in tab.items():
        if num > 1:
            print(key)

    #Q1.1 : find the repeated items in a given list, print out the results
    #   NOTE: the value range of each item will be 0 <= value < 10
    # a= [3, 5, 0, 1, 3, 0, 2, 7, 0, 9]

    # tab = [0]*10

    #Q2: find the repeated series in a give list of list, print out the results
    sList = [[1, 2], [3, 0, 7], [0], [1, 2], [3, 0], [0], [3, 1, 2]]
    #                ^^^^^^^^^ series
    # [1,2]
    # [0]
    #HW0910

    # for i in range(0,len(sList)):
    #     sList[i] = tuple(sList[i])
    # print(sList)

    tab = {} #key: tuple, value: show times

    for i in sList:
        if tuple(i) not in tab:
            tab[tuple(i)] = 1
        else:
            tab[tuple(i)] += 1
    # print(tab)

    for pair, count in tab.items():
        if count > 1:
            print(list(pair))        

    return


def basic_dict():
    '''
    == search ===
                      time complexity        memory          space complexity  
    list          :      O(N)                ordered         O(1)
    look-up table :      O(1)                unordered       O(N)
     
    
    '''
    '''
    John -> 90
    Apple => 82
    Jason -> 95
    Aaron -> 88
    Bryan -> 89
    ^^^^^    ^^^
     key      value
     ^^^^
      unique <=== immutable <=> hashable
    '''

    tab = {"John": 90, "Apple": 82, "Jason": 95, "Aaron": 88, "Bryan": 89}

    # --- init ----
    memo = {}
    memo = dict()
    memo = dict(tab)
    print(memo)

    # --- insert/replace --- O(1)
    memo["Vic"] = 60
    print(memo)
    memo["Aaron"] = 87
    print(memo)

    print("-------")
    # -- search/find ---- O(1)
    if "Vic" in memo:
        memo["Vic"] = 100
    if "Ken" not in memo:
        print("Ken is not found")

    # -- loop --- dict -> list
    # .keys() : return a list of keys
    keyList = list(memo.keys())
    print(keyList)
    for key in memo.keys():
        print("%s %d" % (key, memo[key]))

    # .items() : return a list of tuples, each tuple follows the format (key, value)
    print(list(memo.items()))
    #[('John', 90), ('Apple', 82), ('Jason', 95), ('Aaron', 87), ('Bryan', 89), ('Vic', 100)]
    for x in memo.items():
        # x <== ('Aaron', 87)
        print("%s %d" % (x[0], x[1]))

    for name, score in memo.items():
        print("%s %d" % (name, score))

    # --- erase --
    # time complexity : O(1)
    # .pop(key) : remove the pair with the key, return the "poped" value
    print(memo)
    #Q: remove "Bryan" data from memo

    memo.pop("Bryan")
    print(memo)

    #Q: remove "VK" data from memo
    key = "VK"
    if key in memo:
        memo.pop(key)
    else:
        print("key = %s does not exist" % key)


def leetcode_two_sum():
    #Q: Given a list, print out all pairs with the sum-up value equal to "target"
    # (x,y) and (y,x) are treated as the same pair. Don't print out the repeated pairs
    a = [2, 4, 9, 6, 1, 4, 0, 6, 9]
    target = 10
    # 4,6
    # 9,1

    print("------ method 0: O(N^2)------")
    # time complexity : O(N^2)
    # space complexity : O(N)
    tab = {}  # key: num , val: X  => {4:0, 6:0, 9:0, 1:0}
    for i in range(len(a)):
        for j in range(i + 1, len(a), 1):
            if a[i] + a[j] == target and a[i] not in tab:
                print("%d,%d" % (a[i], a[j]))
                tab[a[i]] = "X"
                tab[a[j]] = "X"

    print("------ method 1: O(N)------")
    #time complexity : O(N)
    #space complexity : O(N)
    a = [2, 4, 9, 6, 1, 4, 0, 6, 9]
    target = 10
    tab = {}
    # collection : O(N)
    for i in range(len(a)):
        tab[a[i]] = "X"

    #print(tab) #{2: 'X', 4: 'X', 9: 'X', 6: 'X', 1: 'X', 0: 'X'}

    # analysis : O(N)
    for i in range(len(a)):
        #a[i] => find target-a[i] is in tab?
        if target - a[i] in tab:
            print("%d, %d" % (a[i], target - a[i]))
            tab.pop(a[i])  #O(1)
            tab.pop(target - a[i])  #O(1)

    print("------ method 1: O(N) w/ same values in pairs------")
    #time complexity : O(N)
    #space complexity : O(N)
    a = [2, 4, 9, 6, 5, 1, 4, 5, 5, 5, 0, 6, 9]
    target = 10
    # 4, 6
    # 9, 1
    tab = {}  # key : num, value: show times
    # collection : O(N)
    for i in range(len(a)):
        if a[i] not in tab:
            tab[a[i]] = 1
        else:
            tab[a[i]] += 1
    #print(tab)  #{2: 1, 4: 2, 9: 2, 6: 2, 5: 1, 1: 1, 0: 1}

    # analysis : HW0905
    for i in range(len(a)):
        #exception
        if target - a[i] not in tab:
            continue

        # --- target - a[i] in tab ----- (readibility is good)
        if a[i] == target - a[i]:
            if tab[a[i]] > 1:
                print("%d, %d" % (a[i], target - a[i]))
            tab.pop(a[i])
        else:
            print("%d, %d" % (a[i], target - a[i]))
            tab.pop(a[i])  #O(1)
            tab.pop(target - a[i])  #O(1)

        # # --- print out results
        # if (a[i] != target - a[i]) or (a[i] == target - a[i] and tab[a[i]]>1):
        #     print("%d, %d" % (a[i], target - a[i]))

        # # --- pop out tab
        # tab.pop(a[i])
        # if target-a[i] in tab:
        #     tab.pop(target-a[i])


def basic_string():
    #---- ASCII ---
    # => 128 (7-bit)
    # char type is 8 bit
    # https://www.asciitable.com/   <=== only for look-up
    # 0-9, A-Z, a-z <== continuous range of codes
    #          97 => b=>98
    #--- charactor -> ASCII
    #  ord(charactor) : return ASCII code
    char = "C"
    print(ord(char))

    #--- ASCII -> characotr
    #Q: Give the index of "A" is 0, what is the 17th charactor?
    #  chr(code) : return charactor string
    code = ord("A") + 17
    print(chr(code))


def leetcode_alphabet_histogram():
    s = "b&. a.bc*$== z- a$p "
    '''
    Q: Given a string, find the histogram of lower-case alphabet. 
       and print the results in the following format (in alphabet order)

       a 2
       b 2
       c 1
       p 1
       z 1    
    '''
    '''
       a => 0
       b => 0
       c => 0
       ...
       z => 0
    '''
    # KES algorithm : use data index to create look-up table (LUT)
    hist = [0] * 26
    #hist = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0,0, 0, 0, 0, 0,0, 0, 0, 0, 0,0, 0, 0, 0, 0,0]
    #       0  1  2  3  4  5                                                      25
    #       a  b  c  d  e  f ....
    #
    #time complexity : O(N)
    #space complexity: O(1) <=== KES algorithm "usually" leads to best space complexity

    for char in s:  #<==== O(N)
        if ord("a") <= ord(char) <= ord("z"):
            idx = ord(char) - ord("a")
            hist[idx] += 1

    for i in range(26):  #<==== O(1)
        if hist[i] != 0:
            print(chr(ord("a") + i) + " " + str(hist[i]))
            #print("%s %d" % ( chr(ord("a") + i), hist[i]))

    print("-------dict ----")
    s = "b&. a.bc*$== z- a$p "
    '''
    Q: Given a string, find the histogram of lower-case alphabet. 
       and print the results in the following format (in alphabet order)
    
       a 2
       b 2
       c 1
       p 1
       z 1    
    '''
    tab = {}  # key: alphabet      value: show times
    # tab = {"b":2, "a":2, "c":1, "z":1, "p":1, }
    # HW0910 review

    for c in s:
        if ord("a") <= ord(c) <= ord("z"):
            if c not in tab:
                tab[c] = 1
            else:
                tab[c] += 1

    for i in range(26):
        key = chr(ord("a") + i)
        if key in tab:
            print("%s %d" % (key, tab[key]))


def basic_mutable_copy():
    #--- "immutable" variable copy
    a = 5
    b = a  #deep copy
    print("a= %d, b= %d" % (a, b))
    b = 0
    print("a= %d, b= %d" % (a, b))

    #--- "mutable" variable copy
    a = [6, 3, 9]  # a represents memory address of the list
    b = a  # shallow copy
    print("a= %s, b= %s" % (str(a), str(b)))
    b[0] = -1
    print("a= %s, b= %s" % (str(a), str(b)))

    #--- immutable/mutable
    '''
    immutable variable type: integer, float, string, tuple (TBV)
        - copy : deep copy

    mutable variable type: list, dict (TBV)
        - copy : shallow copy
    

    For example: 
    name = "John"
    # => "Aohn"
    name[0] = "A" <== (X) because string is an immutable variable
    '''

    print("---- deep copy for list----")
    a = [6, 3, 9]
    #--method 0-- copy for each element
    b = []
    for x in a:
        b += [x]
    #--method 0.1----
    b = [x for x in a]

    #---- OVA------
    #Q: get all elements greater than 5 in a, copy them to a new list p
    # => p = [6, 9]

    p = [x for x in a if x > 5]
    print(p)
    #--------------

    #--method 1-- use :
    b = a[:]

    #--method 2-- use list()
    b = list(a)

    print("a= %s, b= %s" % (str(a), str(b)))
    b[0] = -1
    print("a= %s, b= %s" % (str(a), str(b)))


def basic_call_by_reference():
    #Q: append "-1" to a integer list
    def appendMinusOne(x):  # x = d <==shallow copy
        x.append(-1)  # (yes ) #加蓋

        #x = x + [-1] # ( no) #拆掉重蓋

        #x += [-1]  # (yes ) #加蓋

        print("x= %s" % str(x))

    d = [3, 1, 2]
    print("(before) d= %s" % str(d))
    appendMinusOne(d)  #=> [3, 1, 2, -1]
    print("(after) d= %s" % str(d))

    # --- full permission -- call-by-reference <== shallow copy for mutable variable
    # --- full permission w/o changing the original - deep copy
    d = [3, 1, 2]
    print("(before) d= %s" % str(d))
    appendMinusOne(list(d))  #=> [3, 1, 2]
    appendMinusOne(d[:])  #=> [3, 1, 2]
    print("(after) d= %s" % str(d))
    # --- read permission for list--- tuple
    print("-------------")
    d = [3, 1, 2]  #<=== mutable
    d = tuple(d)  # (3, 1, 2) <== immutable
    #d[0]= -1 # (-1, 1,2) <== (X)
    print(d)
    #appendMinusOne(d) (X) <== inside the function, try to change the value in tuple
    for x in d:
        print("...%d" % x)
    name = "John"
    #name[0]= "L" # (X) <== string is immutable
    for x in name:
        print("...%s" % x)


def basic_bubble_sort_descending():
    x = [5, 1, 3, 2, 7, 0]
    # HW0322
    g = len(x)
    for i in range(g):
        for j in range(g - 1 - i):
            if x[j] < x[j + 1]:
                x[j], x[j + 1] = x[j + 1], x[j]
    print(x)


def entry_first_class():
    print("123")
    a = 5
    b = 3
    c = a + b
    print(c)
    print("I am at global place")


def basic_operators():
    a = 5
    b = 2
    #Q: if a is 5, print out "a is 5"
    #   else if b is not equal to 2, print out "b is not 2"

    if a == 5:
        print("a is 5")
    elif b != 2:
        print("b is not 2")
    else:
        pass

    # logic
    print(a == 5)
    print(a == 5 or b != 2)

    # arithmetic operations
    # +, -, *, /
    # +=, -=, *=, /=

    #Q: add 2 to a
    a = 5
    a = a + 2  #(有可能)改變位址

    a = 5
    a += 2  #位址不變

    # % (mod)
    print(7 % 3)  #=> 1
    print(15 % 4)  # => 1

    print("--- simplified if-else expression -----")
    #Q: Given x value, decide y value
    # ==> if x is positive, y is set to 1. Otherwise, y is set to -1
    x = 2
    if x > 0:
        y = 1
    else:
        y = -1
    print(y)

    y = 1 if x > 0 else -1
    print(y)
    #Q: Given x value decide how to operate the list l
    # ==> if x is positive, append 1 to list l. Otherwise, append 0 to list l
    x = -5
    l = [5, 3, 4]
    # x > 0 => l = [5, 3, 4, 1]
    # otherwise => l = [5, 3, 4, 0]
    #l.append(1) if x > 0 else l.append(0)
    l.append(1 if x > 0 else 0)

    print(l)


def basic_print_usage():
    # %d for integer
    a = 3
    print("a is %d" % a)
    b = -1
    print("a are %f, lkj is %d" % (a, b))

    # %s for string
    name = "John"
    #Q: "John is my friend"
    #    ^^^^ name
    print("%s is my friend" % name)

    score = 95
    #Q: "John has the score 95"
    #    ^^^^ name          ^^ score
    print("%s has the score %d" % (name, score))

    # %f for floating point (defaut 6 floating points)
    pi = 3.1415926
    print("pi is %.7f" % pi)
    print("pi is %.3f" % pi)
    print("pi is %.2f" % pi)

    # -- everything can be printed after str()
    pi = str(pi)  # pi = "3.1415926"
    print("pi is %s" % pi)

    return


def basic_list_i():
    # regular variable
    a = 5
    b = 3
    c = a + b

    a = [3, 5, 4, 1, 2]  # len(a) == 5
    #    0  1  2  3  4
    #    -5 -4 -3 -2 -1
    #                -6 <== (X) NOT ALLOWED

    # a: memory address
    # [] : operator / locator
    # a[0] <== the 0th element of a (address)

    #1st element (index-0 element)
    print("%d" % a[0])

    # length of list (container) : len(list name)
    print("length of a is %d" % len(a))

    #last element
    print("%d" % a[len(a) - 1])
    print("%d" % a[-1])

    #Q: change the index-2 value from 4 to 0
    a[2] = 0
    print("this is %s" % str(a))

    # list operation
    a = [3, 5, 1]
    b = [3, 2]
    #Q: connect a and b together and become c
    c = a + b
    print("c is a cabination of a+b= %s" % str(c))

    #Q : append list b to a list
    a = [3, 5, 1]
    b = [3, 2]
    a = a + b  #a位址改變 (拆掉重蓋)
    print(a)

    a = [3, 5, 1]
    b = [3, 2]
    a += b  #a位址不變 （加蓋）
    print(a)

    print("---- : operator -----")
    a = [3, 2, 5, 1, 6, 7]
    #   0  1  2  3  4  5
    #      ^^^^^^^^
    print("index-1 to index-3 elements : %s" % a[1:4:1])

    # a[ starting index boundary  : ending index boundary    :  increment ]
    #           inclusive                exclusive                 can ignore if 1
    #       can ignore if beginning  can ignore if to the end

    print("index-2 to index-4 elements : %s" % a[2:5:1])
    print("index-1 to index-5 elements : %s" % a[1::1])
    print("index-0 to index-3 elements : %s" % a[:4:1])
    print("index-3 to index-1 elements : %s" % a[3:0:-1])
    print("index-3 to index-0 elements : %s" % a[3::-1])
    print("reverse entire a : %s" % a[::-1])

    #Q: pop out the first element
    a = [3, 2, 5, 1, 6, 7]
    a = a[1:]
    print(a)

    return


def basic_for_loop():
    a = [3, 5, 1, 4, 2]
    #Q: print out every element plus 1
    # 4
    # 6
    # 2
    # 5
    # 3

    # --- direct access ------
    for x in a:
        print("%d" % (x + 1))

    # ---- index access ------
    for i in [0, 1, 2, 3, 4]:
        print("%d" % (a[i] + 1))

    print("---------------")
    #Q: pinrt a in reversed order
    # 2
    # 4
    # 1
    # 5
    # 3
    for i in range(4, -1, -1):
        print("%d" % (a[i]))

    print("---------------")
    a = [3, 5, 1, 4, 8, 3, 2]
    #   0  1  2  3  4  5  6
    #Q: print out all elements with odd index
    # 5

    # 4
    # 3

    for x in range(0, 7):
        if x % 2 != 0:
            print(a[x])

    return


def basic_while_usage():
    # break  : break from the most recent loop
    # continue  : skip the remaining code in current iteration and go to the next one
    # pass : pass

    a = 5
    b = 3
    if a == 5:
        pass
    else:
        pass

    # while satisfied condition
    a = [3, 5, 4, 1, 2]
    i = 0
    # while True : #Step 0: assume inifinite loop
    while i < len(a):  #Step 3(optional): update "satified" = ~"ending"
        #Step 1: figure out general condition
        print(a[i])
        i += 1

        # #Step 2: ending condition
        # if i == len(a):
        #     break

    # logic operation
    '''
    ~(p and q) = ~p or ~q
    ~(p or q) = ~p and ~q
    ~(p and (a or b)) = ~p or ~(a or b) = ~p or (~a and ~b)    
    '''


def basic_range_usage():
    #SKIP
    return


# def leetcode_99_multiply_table():
#     #HW0307
#     # Q1: print out 3 的九九乘法表
#     # 3x1= 3
#     # 3x2 = 6
#     # 3x3 = 9
#     #...
#     # 3x9 = 27
#     a = [1, 2, 3, 4, 5, 6, 7, 8, 9]
#     b = 3
#     for i in a:
#         c = b * i
#         print("3的99乘法為: %d * %d =  %d " % (b, i, c))
#     return

#HW0307 bonus
#Q2 : print out entire 九九乘法表
# 2x1= 2
# 2x2 =4
#...
# 2x9 =18
#
# 3x1=3
#..
# 3x9 = 27
#
# 4..
# 9x9 = 81


def leetcode_99_multiply_table():
    x = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    for i in range(0, 9, 1):
        for j in range(0, 9, 1):
            print("%d * %d = %d" % (x[i], x[j], x[i] * x[j]))
            if j == 8 and i < 8:
                print(f"下一個為 {x[i+1]} 的99乘法")

    print("--- alternative approach---")
    for y in range(2, 10):
        for x in range(1, 10):
            print("%d x %d = %d" % (y, x, y * x))

        print("-------------------------")
    return


def basic_swap():

    a = 5
    b = 3

    #swap
    a, b = b, a

    #unpack
    x = [3, 5, 2]
    a = x[0]
    b = x[1]
    c = x[2]
    a, b, c = x


def basic_bubble_sort():
    print("---- bubble shifting-----")
    data = [3, 5, 4, 1, 2]
    #      ^^^^^ index-0 vs index-1 : compare
    #          ^^^^^ index-1 vs index-2: compare, swap
    #       3  4, 5, 1, 2
    #             ^^^^ index-2 vs index-3: compare
    #       3, 4, 1, 5, 2
    #                 ^^^ index 3 vs index -4): compare, swap

    # =>  i = [0, , ... , len(data)-2]
    #Q: push the meximum in data to the last position
    # O(N)
    l = len(data)
    for i in range(0, l - 1, 1):  # [0, ...., l-2]
        if data[i] > data[i + 1]:
            data[i], data[i + 1] = data[i + 1], data[i]

    print("bubble shifting : %s" % str(data))

    print("---- bubble sorting-------")
    # time complexity : O(N^2)

    data = [3, 5, 4, 1, 2]
    #1st loop : l = [len(data), len(data)-1, ....., 2]
    #2nd loop : i = [0, ......, l-2]
    for l in range(len(data), 1, -1):  #N
        for i in range(0, l - 1, 1):  #[0, ......, l-2]
            if data[i] > data[i + 1]:
                data[i], data[i + 1] = data[i + 1], data[i]
    print("bubble sorting : %s" % str(data))

    # [3, 5, 4, 1, 2]
    #  3, 4, 1, 2  5
    #  3, 1, 2  4
    #  1, 2, 3
    #  1, 2


def leetcode_shuffle_two_lists():
    a = [5, 1, 4, 2, 3]
    b = [9, 0, 1, 5, 2]
    c = []
    #Q: shuffle two lists a and b to c following index order
    # NOTE: len(a) == len(b)
    # c =[5, 9, 1, 0, 4, 1, 2, 5, 3, 2]
    # HW0325
    for i in range(len(a)):
        c += [a[i]]
        c += [b[i]]
    print(c)

    print("------ len(a) != len(b)------")
    a = [5, 1, 4, 2, 3]
    b = [9, 0, 1, 5, 2, -1, 6, 7]
    c = []
    #Q: shuffle two lists a and b to c following index order
    # NOTE: len(a) may not equal to len(b)
    # NOTE: You can't assume which is larger
    #
    # c =[5, 9, 1, 0, 4, 1, 2, 5, 3, 2, -1, 6, 7]
    # HW0325 bonus
    lena = len(a)
    lenb = len(b)

    if lena > lenb:
        for i in range(lenb):
            tmpa = [a[i]]
            tmpb = [b[i]]
            tmp = tmpa + tmpb
            c += tmp
        for j in range(lenb, lena, 1):
            tmpa = [a[j]]
            c += tmpa
    elif lena == lenb:
        tmpa = [a[i]]
        tmpb = [b[i]]
        tmp = tmpa + tmpb
        # print(tmp)
        c += tmp
    else:
        for i in range(lena):
            tmpa = [a[i]]
            tmpb = [b[i]]
            tmp = tmpa + tmpb
            c += tmp
        for j in range(lena, lenb, 1):
            tmpb = [b[j]]
            c += tmpb
    print(c)

    # While
    a = [5, 1, 4, 2, 3]
    b = [9, 0, 1, 5, 2, -1, 6, 7]
    c = []

    lena = len(a)
    lenb = len(b)
    i = 0
    while True:
        tmpa = [a[i]]
        tmpb = [b[i]]
        tmp = tmpa + tmpb
        c += tmp
        i += 1
        if lena == i:
            tmpb = b[i:lenb:1]
            c += tmpb
            break
        elif lenb == i:
            tmpa = a[i:lena:1]
            c += tmpa
            break
    print(c)

    print("--------- while- simplified ------")
    a = [5, 1, 4, 2, 3]
    b = [9, 0, 1, 5, 2, -1, 6, 7]
    c = []

    while a or b:
        if a:
            c += [a[0]]
            a = a[1:]

        if b:
            c += [b[0]]
            b = b[1:]

    print(c)

    print("--------- while- simplified v2------")
    a = [5, 1, 4, 2, 3]
    b = [9, 0, 1, 5, 2, -1, 6, 7]
    c = []

    while a or b:
        if a:
            c.append(a.pop(0))

        if b:
            c.append(b.pop(0))

    print(c)


def basic_time_complexity():
    # time complexity
    #  - execution time response due to data size change
    #  - Big-O
    #
    # O(N) : 1st-order relationship
    # O(N^2) : 拋物線關係
    # O(logN)
    # O(NlogN)
    # O(2^N)
    # O(1) : zero-order relationship
    return


def basic_list_ii():
    print("--- append ----")
    '''
        append => complexity : O(1)? O(N)
         => memory size increase => trigger copy => O(N)

         => in Python, when list is memory allocated, additional memory space is reserved
         => append new memory will not trigger additional copy => O(1)
    
    '''
    a = [3, 1, 5]
    #Q: append 0 to a => [3, 1, 5, 0]
    a += [0]  #加蓋 <= O(1), but if += for more than one element <= O(N)?
    a = a + [0]  #拆掉重蓋 <= O(N)
    a.append(9)  #加蓋 <== O(1)

    print("--- erase ----")
    a = [3, 5, 1, 4, 2]
    #Q: erase index-k element => [3, 5, 4, 2]
    k = 2
    a = a[:k] + a[k + 1:]  #拆掉重蓋

    # .pop(index)  : erase the element w/ index, return "poped" value
    #    ==> if the index is not the last element => O(N)
    # .pop()   : erase the last element
    #    => O(1)
    a = [3, 5, 1, 4, 2]
    #Q: erase index-k element => [3, 5, 4, 2], k= 2
    k = 2
    print("pop(%d) : %d => %s" % (k, a.pop(k), str(a)))

    #.remove (element)
    # => O(N)
    a = [3, 5, 1, 4, 2]
    val = 4
    a.remove(val)  #加蓋
    print("remove(%d) => %s" % (val, str(a)))

    # del a[index] <== legacy from C++
    # => time complexity, depending on which index of element is used
    a = [3, 5, 1, 4, 2]
    # Q: delete index-3
    index = 3
    del a[index]  # a.pop(index)
    print("del a[%d] => %s" % (index, str(a)))

    print("--- insert ----")
    # .insert(index, element)
    # => time complexity, depending on which index is used
    #    last index => append => O(0)
    #    otherwise => O(N)
    a = [3, 5, 1, 4, 2]
    #Q: insert 0 to the index-3 position => [3, 5, 1, 0, 4, 2]
    a.insert(3, 0)

    #extend (like insert, but insert multiple element) (self study)


def leetcode_merge_two_sorted_lists():
    a = [2, 3, 5, 7, 9, 10]
    b = [0, 1, 6, 12, 13]
    c = []

    #Q: merge two sorted lists a and b to c, and also make c sorted.
    # c=[0, 1, 2, 3, 5, 6, 7, 9, 10, 12, 13]
    # time complexity must be O(N) <=== ?

    # HW0401
    # HW0523

    print("------ method 0 ------")
    '''
        if 天空下雨 and 地上濕:
            穿雨鞋

        if 天空下雨 為否  or 地上濕 為否:
            不穿雨鞋

        ~(p and q) = ~p or ~q

        ~(a不是空的 and b不是空的) = a是空的 or b是空的
    '''
    # O(N^2)
    while a or b:
        if a and b:
            # if a[0] < b[0]:
            #     c.append(a.pop(0))

            # else:
            #     c.append(b.pop(0))
            c.append(a.pop(0) if a[0] < b[0] else b.pop(0))
        elif a:  # b is empty (implit condition)
            c.append(a.pop(0))
        else:  # a is empty
            c.append(b.pop(0))

    print(c)

    print("------ method 1 ------")
    #O(N^2)
    while a or b:
        if not b or (a and b and a[0] < b[0]):
            c.append(a.pop(0))
        else:
            c.append(b.pop(0))

    print(c)

    print("------ method 2 ------ <== NOT RECOMMENDED")
    # readibility is too low.
    #O(N^2)
    while a or b:
        c.append(a.pop(0) if not b or (a and b and a[0] < b[0]) else b.pop(0))

    print("------ method 3 ------")
    #O(N^2)
    while a or b:  #N
        # a, b => x
        x = a if not b or (a and b and a[0] < b[0]) else b  #shallow copy

        # x.pop(0) => c
        c.append(x.pop(0))  #N

    print("------ method 4 ---- time complexity optimization --")
    # Achieve real O(N).
    #      HINT : don't change the size of list
    a = [2, 3, 5, 7, 9, 10]
    b = [0, 1, 6, 12, 13]
    c = []

    #HW0812
    while a or b:  #N
        if not b or (a and b and a[-1] > b[-1]):
            c.append(a.pop(-1))  #1
        else:
            c.append(b.pop(-1))
    c = c[::-1]  #N (deep copy) #拆掉重蓋
    print(c)

    #練習comprehension寫法
    # while a or b:
    #     c.append(
    #         a.pop(-1) if not b or (a and b and a[-1] > b[-1]) else b.pop(-1))
    # c = c[::-1]
    # print(c)

    #-------------------------


#     while a or b:
#         if a:
#             c += [a[0]]
#             a = a[1:]
#         if b:
#             c += [b[0]]
#             b = b[1:]
#     print(c)

#     for l in range(len(c), 1, -1):
#         for i in range(0, l-1, 1):
#             if c[i] > c[i+1]:
#                  c[i], c[i+1] = c[i+1], c[i]
#     print(c)

# #
#     while a < len(a) and b < len(b):
#         if a[acount] < b[bcount]:
#             c += a[acount]
#             acount += 1
#         else:
#             c += b[bcount]
#             bcount += 1
#     while a < len(a):
#         c += a[acount]
#         acount += 1
#     while b < len(b):
#         pass

#     i = 0
#     j = 0

#     while i < len(a) and j < len(b):
#         if a[i] <= b[j]:
#             c.append(a[i])
#             i += 1
#         else:
#             c.append(b[j])
#             j += 1
#     c += a[i:]
#     c += b[j:]
#     return c


def review_May_progress():
    # list_i : get a range of data from a list a[::]
    data = [3, 5, 1, 4, 2, 0]
    #Q: print out elements in data ranging from index-3 to the end
    print(data[3::1])
    #print(data[3:])

    # bubble sorting => double loop => basis of "search"
    data = [3, 5, 1, 4, 2, 0]
    #Q: bubble sorting, acending sort
    for N in range(len(data), 1, -1):  #[ len(data) , .., 2    ]
        for i in range(0, N - 1, 1):  # [0,, ...., N-2]
            if data[i] > data[i + 1]:
                data[i], data[i + 1] = data[i + 1], data[i]
    print(data)

    # list_ii : built-in method for append, pop => continue..

    return


def leetcode_stock_trade_i():
    '''

    https://leetcode.com/problems/best-time-to-buy-and-sell-stock/description
    
    
    You are given an array prices where prices[i] is the price of a given stock on
    the ith day.
    
    You want to maximize your profit by choosing a single day to buy one stock and
    choosing a different day in the future to sell that stock.
    
    Return the maximum profit you can achieve from this transaction. If you cannot
    achieve any profit, return 0.
    
    
    
    Example 1:
    
    Input: prices = [7,1,5,3,6,4]
    Output: 5
    Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit =
    6-1 = 5. Note that buying on day 2 and selling on day 1 is not allowed because
    you must buy before you sell. 
    
    Example 2:
    Input: prices = [7,6,4,3,1]
    Output: 0
    Explanation: In this case, no transactions are done and the max profit = 0.
    
    
    Constraints:
    
    1 <= prices.length <= 10^5
    0 <= prices[i] <= 10^4

    Expected best time complexity : O(N)
    
    '''
    '''
     7  1  5  3  6  4
                    s
        b
     0     4  2  5  3  <== max = 5


             7 2 5 1 7 4
    index              h
                   t
    profit   0   3   6 3
    '''

    def maxProfit(prices):
        #HW0816
        t = 0
        maxProfit = 0
        for h in range(0, len(prices), 1):
            if prices[h] >= prices[t]:
                profit = prices[h] - prices[t]
                if profit > maxProfit:
                    maxProfit = profit
            else:
                t = h

        return maxProfit

    prices = [7, 1, 5, 3, 6, 4]
    print("max profit : %d (ans 5)\n" % maxProfit(prices))

    prices = [7, 6, 4, 3, 0]
    print("max profit : %d (ans 0)\n" % maxProfit(prices))

    prices = [4, 5, 4, 3, 7, 6, 9, 1, 4]
    print("max profit : %d (ans 6)\n\n" % maxProfit(prices))

    print("----------")
    '''
             7 2 5 1 7 4
             h  <== buy-index
                     t  <== sell-index
             0 5 2 6     <== max = 6
    
    '''

    def maxProfitRL(prices):
        maxProfit = 0
        t = len(prices) - 1

        for h in range(len(prices) - 1, -1, -1):
            if prices[h] < prices[t]:
                profit = prices[t] - prices[h]
                if profit > maxProfit:
                    maxProfit = profit
            else:
                t = h
        #HW0826 : from right to left. O(N)
        return maxProfit

    prices = [7, 1, 5, 3, 6, 4]
    print("max profit : %d (ans 5)\n" % maxProfitRL(prices))

    prices = [7, 6, 4, 3, 0]
    print("max profit : %d (ans 0)\n" % maxProfitRL(prices))

    prices = [4, 5, 4, 3, 7, 6, 9, 1, 4]
    print("max profit : %d (ans 6)\n\n" % maxProfitRL(prices))


def leetcode_stock_trade_iii():
    '''
    https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/description/
    
    You are given an array prices where prices[i] is the price of a given stock on the ith day.
    
    Find the maximum profit you can achieve. You may complete at most two transactions.
    
    Note: You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).
    
    Example 1:
    Input: prices = [3,3,5,0,0,3,1,4]
    Output: 6
    Explanation: Buy on day 4 (price = 0) and sell on day 6 (price = 3), profit = 3-0 = 3.
    Then buy on day 7 (price = 1) and sell on day 8 (price = 4), profit = 4-1 = 3.
    
    Example 2:
    Input: prices = [1,2,3,4,5]
    Output: 4
    Explanation: Buy on day 1 (price = 1) and sell on day 5 (price = 5), profit = 5-1 = 4.
    Note that you cannot buy on day 1, buy on day 2 and sell them later, as you are engaging multiple transactions at the same time. You must sell before buying again.
    
    Example 3:    
    Input: prices = [7,6,4,3,1]
    Output: 0
    Explanation: In this case, no transaction is done, i.e. max profit = 0.
    
    Constraints:
    
    1 <= prices.length <= 10^5
    0 <= prices[i] <= 10^5
    '''
    '''
    if only trade once , LR
              7, 1, 5, 3, 6, 4   => f({7, 1, 5, 3, 6, 4}) also includes the process of
                             h      f({7}), f({7,1}), f({7, 1, 5})....
                 t  
    profit    0  x  4  2  5  3
    maxprofit 0  0  4  4  5  5


    f({a, b, c, d}) = max {  
                        f({})           + f({a, b, c, d}),
                        f({a})          + f({b, c, d}),
                        f({a,b})        + f({c,d}),
                        f({a,b,c})      + f({d}),
                        f({a, b, c, d}) + f({})
                      }

    //----- optimized O(N) ----

    #LR <== create a table
    

    #RL <=== create a table


    # combination
    maxProfit =0
    for i in [0, 1, 2, 3] <== 切開的index   <== N
       profit= LR[] + RL[]   <== 1
       compare profit vs max Profit
    

    //----- straight-forward O(N^2) ----
    maxProfit =0
    for i in [0, 1, 2, 3] <== 切開的index   <== N
       profit= LR + RL  <=== N
       compare profit vs max Profit
    
    '''

    # def maxProfit(prices):
    #     LP = [0] * len(prices)
    #     RP = [0] * len(prices)
    #     print(LP)
    #     maxProfit = 0
    #     lh = 0
    #     rt = len(prices) - 1
    #     for t in range(len(prices)):
    #         if prices[t] >= prices[lh]:
    #             LP[t] = prices[t] - prices[lh]
    #         else:
    #             lh = t
    #         for rh in range(rt, t, -1):
    #             if prices[rh] <= prices[rt]:
    #                 RP[rh] = prices[rt] - prices[rh]
    #             else:
    #                 rt = rh
    #         if t == len(prices)-1:
    #             break
    #         profit = LP[t] + RP[t + 1]
    #         if profit > maxProfit:
    #             maxProfit = profit
    #         # if t == rt:
    #         #     break
    #     # HW0830
    #     return maxProfit  # TBD

    def maxProfit(prices):
        #time complexity : O(N)
        #space complexity : O(N) (LP, RP)

        LP = [0] * len(prices)
        RP = [0] * len(prices)
        #print(LP)
        maxProfit = 0
        lh = 0
        rt = len(prices) - 1
        for t in range(len(prices)):
            if prices[t] >= prices[lh]:
                LP[t] = prices[t] - prices[lh]
            else:
                lh = t
        for h in range(rt, -1, -1):
            if prices[h] <= prices[rt]:
                RP[h] = prices[rt] - prices[h]
            else:
                rt = h
        for i in range(len(prices)):
            if i < len(prices) - 1:
                profit = LP[i] + RP[i + 1]
            else:
                profit = LP[i]
            if profit > maxProfit:
                maxProfit = profit
            # if t == rt:
            #     break
        # HW0830
        return maxProfit  # TBD

    prices = [1, 3, 5, 4, 3, 7, 6, 9, 2, 4]
    print("max profit : %d (ans 10)\n\n" % maxProfit(prices))

    prices = [1, 2, 4, 2, 5, 7, 2, 4, 9, 0]
    print("max profit : %d (ans 13)\n\n" % maxProfit(prices))

    prices = [3, 3, 5, 0, 0, 3, 1, 4]
    print("max profit : %d (ans 6)\n\n" % maxProfit(prices))

    prices = [1, 2, 3, 4, 5]
    print("max profit : %d (ans 4)\n\n" % maxProfit(prices))

    prices = [7, 6, 4, 3, 1]
    print("max profit : %d (ans 0)\n\n" % maxProfit(prices))

    # 4, 5, 4, 3, 7, 6, 9, 1, 4
    #                         s
    #                      b
    #    1        4  3  6     3


def leetcode_lonest_substring_without_repeating():
    #https://leetcode.com/problems/longest-substring-without-repeating-characters/
    
    # Given a string s, find the length of the longest substring
    #  without repeating characters.
    
    
    
    # Example 1:
    
    # Input: s = "abcabcbb"
    # Output: 3
    # Explanation: The answer is "abc", with the length of 3.
    
    # Example 2:
    # Input: s = "bbbbb"
    # Output: 1
    # Explanation: The answer is "b", with the length of 1.
    
    # Example 3:
    # Input: s = "pwwkew"
    # Output: 3
    # Explanation: The answer is "wke", with the length of 3.
    # Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.
    
    
    # Constraints:
    
    # 0 <= s.length <= 5 * 10^4
    # s consists of English letters, digits, symbols and spaces

    def lengthOfLongestSubstring(s):
        #HW0914
        # O(N^3) <== minimum requirement
        
        # for h...
        #    for <== search
        ##tab ={} #key:substring #value: 1
        tmp = ""
        t = 0
        substrMaxLen = 0
        for h in range(len(s)): #O(N)
            if s[h] not in tmp: # O(N) equivalent to "find a in ["a", "b", c"] "
                tmp = tmp + s[h]
                #print(tmp)
            else:
                while s[h] in tmp: # O(N^2) move the "t" to the position after the repeating charactor
                    tmp = tmp[1:]
                    t += 1
                tmp += s[h]
            if len(tmp) > substrMaxLen:
                substrMaxLen = len(tmp)
            
        return substrMaxLen #TBD
    

    print("%s => %d (ans 3)" % ("abcabcbbac", lengthOfLongestSubstring("abcabcbbac")))
    print("%s => %d (ans 1)" % ("bbbbb", lengthOfLongestSubstring("bbbbb")))
    print("%s => %d (ans 3)" % ("pwwkew", lengthOfLongestSubstring("pwwkew")))


    print("---------- O(N) ----------")
    '''     0  1  2  3  4  5  6  7  8  9
            a  b  c  a  b  c  b  b  a  c
                                       h
                                 t
       len  1  2  3                 2  3
    maxLen  1  2  3                 3  3

    tab = {"a":8, "b":7, "c":9}

    '''

    def getLongestSub(s):
        #time complexity : O(N)
        #space complexity : O(1) <== need explanation
        
        t = 0
        tab= {} # key : charactor, value : last appeared index
        maxLen = 0
        
        for h in range(len(s)):  #N
            char = s[h] #"c"
            # if last appeared index of c >= t => update
            # otherwise, => compare with the max
            if char in tab and tab[char] >= t: #O(1)
                #pass => update
                t = tab[char] +1
            else: #=> compare with max
                if h-t+1 > maxLen:
                    maxLen = h-t+1
            tab[char] = h
            
        return maxLen 
    
    
    print("%s => %d (ans 3)" % ("abcabcbbac", getLongestSub("abcabcbbac")))
    print("%s => %d (ans 1)" % ("bbbbb", getLongestSub("bbbbb")))
    print("%s => %d (ans 3)" % ("pwwkew", getLongestSub("pwwkew")))
    

    print("---------- O(N) ----------")
    '''     0  1  2  3  4  5  6  7  8  9
            a  b  c  a  b  c  b  b  a  c
                                       h
                                 t
       len  1  2  3                 2  3
    maxLen  1  2  3                 3  3

    tab = []

    '''

    def getLongestSubKES(s):
        #time complexity : O(N)
        #space complexity : O(1)
        t = 0
        maxLen = 0
        tab = [-1]*128 # index : ASCII code, value: last appeared index
        #HW0919 : Don't use dict
        for h in range(len(s)):
            char = s[h]
            if tab[ord(char)] >= t :
                t = tab[ord(char)] + 1
            else:
                if h - t + 1 > maxLen:
                    maxLen = h - t + 1
            tab[ord(char)] = h
            
            
        return maxLen 


    print("%s => %d (ans 3)" % ("abcabcbbac", getLongestSubKES("abcabcbbac")))
    print("%s => %d (ans 1)" % ("bbbbb", getLongestSubKES("bbbbb")))
    print("%s => %d (ans 3)" % ("pwwkew", getLongestSubKES("pwwkew")))

    

#practice

da = [5, 2, 3, 55, 21, 12, 552, 112]

for N in range(len(da), 1, -1):  # [8,7,6,5,4,3,2] 還有幾個數需要比較
    for i in range(0, N - 1, 1):  #[0,...N-2] 要比較到倒數第二個 N-1不含它自已
        if da[i] > da[i + 1]:
            da[i], da[i + 1] = da[i + 1], da[i]





def leetcode_roman_integer():
    # https://leetcode.com/problems/roman-to-integer/description/
    '''
    Symbol       Value
    I             1
    V             5
    X             10
    L             50
    C             100
    D             500
    M             1000
    '''

    '''
    VIII
    IV =>4
    IX => 9
    XIV => 14

    XC => 90

    CD => 400
    
    '''
    
    def romanToInteger(s):
        #HW0924
        tab = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000} 
        res = tab[s[-1]]
        for i in range(len(s)-2,-1,-1):
            if tab[s[i]] < tab[s[i+1]]:
                res = res - tab[s[i]]
            else:
                res = res + tab[s[i]]
            print(res)    
                
                
                
        
        return res #TBD

    s= "III"
    print("%s->%d (ans: 3)" % (s, romanToInteger(s)))
    
    s= "LVIII"
    print("%s->%d (ans: 58)" % (s, romanToInteger(s)))
    
    s= "MCMXCIV"
    print("%s->%d (ans: 1994)" % (s, romanToInteger(s)))
    #
    s= "LCLV"
    print("%s->%d (ans: 105)" % (s, romanToInteger(s)))


def leetcode_integer_to_roman():
    # https://leetcode.com/problems/integer-to-roman/description/

    def intToRoman(num):
        #HW0928
        #HW1018
        tab = {"I": 1, "IV":4, "V": 5, "IX": 9, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
        res = ""
        while num:
            if num >= 1000:
                res += "M"
                num -= 1000
            elif 900 <= num:
                res += "CM"
                num -= 900
            elif 500 <= num < 900:
                res += "D"
                num -= 500
            elif 400 <= num < 500:
                res += "CD"
                num -= 400
            elif 100 <= num < 400:
                res += "C"
                num -= 100
            elif 90 <= num < 100:
                res += "XC"
                num -= 90
            elif 50 <= num < 90:
                res += "L"
                num -= 50
            elif 40 <= num < 50:
                res += "XL"
                num -= 500
            elif 10 <= num < 40:
                res += "X"
                num -= 10
            elif 5 <= num < 10:
                res += "V"
                num -= 5
            elif 4 <= num < 5:
                res += "IV"
                num -= 4
            else:
                res += "I"
                num -= 1
            
        return res #TBD


    num = 58
    print("%d => %s (ans: LVIII)" % (num, intToRoman(num))) 
    
    num = 1994
    print("%d => %s (ans: MCMXCIV)" % (num, intToRoman(num)))
