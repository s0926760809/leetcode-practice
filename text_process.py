import re
import json

'''
Regular expression

- cheat sheet
  https://www.geeksforgeeks.org/python-regex-cheat-sheet/

  \d : digit
  \D : non-digit
  +  : times >= 1
  *  : times >= 0
  \s : space
  \S : non-space
  [0-9] : from 0-9
  [a-z] : from a-z
  [A-Z] : from A-Z

- string functions
  .startswith(symbol) : return whether the string starts with the symbol
  .endswith(symbol) : return true if the string ends with the symbol

- search

  re.findall(r"pattern", string) => return list of results

  re.search(r"pattern", string) => return "regular expression object"
   => .group(), .group(0): to get the target pattern
   => .group(n)          : to get the target "group" pattern

  re.sub(r"old pattern", "new string", string) => return modified string

'''


def basic_text_process():
    # file io
    with open("in.input", "r") as fp:
        strIn = fp.read()
        fp.close()

    print(strIn)
    print("----------")

    
    '''
    Q: parse all w<digits>,<0/1>, sorting, and output to a .csv => out.csv
    
    '''
    #--- findalll----
    reList = re.findall(r"w\d+\s*,\s*\d", strIn)
    print(reList)

    print("----------")

    #---- for loop  + search
    res = {} # key: wN value: 0,1
    for oneLine in strIn.split("\n"):
        if len(oneLine)== 0:
            continue
            
        if oneLine.startswith("#"):
            continue

        oneLine = re.sub(r" ", "", oneLine) #<== SUGGESTED
        

        reObj = re.search(r"w(\d+)\s*,\s*([0-1])", oneLine)
        if reObj is None:
            continue
    
        print("= %s"% oneLine)
        print("  => group() : %s" % reObj.group())
        print("  => group(0): %s" % reObj.group(0))
        print("  => group(1): %s" % reObj.group(1))
        print("  => group(2): %s" % reObj.group(2))

        id = reObj.group(1)
        flag = reObj.group(2)
        res["w%s"%id]= int(flag)

    print("---------")
    print(res)

    '''
    res_list = list(res.items())
    res_list.sort(key = lambda x : int(x[0][1:]))
    res = dict(res_list)
    print(res)
    '''
    res= dict(sorted(res.items(), key= lambda x : int(x[0][1:])))
    print(res)

    #generate output string
    oStr = ""
    for ids,flag in res.items():
        oStr += "%s,%d\n" % (ids, flag)

    print(oStr)

    with open("output.csv", "w") as fp:
        fp.write(oStr)
        fp.close()

    # Vibe-coding for RE topic.

    return





if __name__ == '__main__':
    basic_text_process()