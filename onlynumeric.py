lst=[2,3,4.5,"kishan",3+5j,True,4,[10,110,"Lion"]]
n=[]
for i in lst:
    if type(i) == list:
        for j in i:
            if type(j) == int or type(j) == float:
                n.append(j)
    elif type(i) == int or type(i) == float:
        n.append(i)

print(n)

## def factorial

def factorial(n):
    if n == 0 or n ==1:
        return 1
    else:
        return n * factorial(n-1)
    

print(factorial(5))

## revers 
str = "kishan"
print(str[::-1])

## wordcount
import re
def wordcount(str):
    parts = str.split(" ")
    counts = {}
    pattern=r'[^a-zA-Z]'
    for p in parts:
        p=re.sub(pattern,"",p)
        counts[p] = counts.get(p,0) + 1
    return counts

str = "this is a word count example . & this is to check if word count is working"
print(wordcount(str))

# find pair of element equalt sum
lst=[2,3,4,5,6,1]
k=7
n=[]
for i in range(len(lst)):
    for j in range(i +1, len(lst)):
        if (lst[i] + lst[j]) == k:
            print((lst[i],lst[j]))
            n.append([lst[i],lst[j]])

print(n)


## string comparison / angram 
str1 = "abcdeaaa"
str2 = "aaaadcbe"
status="matched"
anagramlst={}
for i in str1:
    anagramlst[i]=anagramlst.get(i,0)+1

for j in str2:
    if(anagramlst.get(j) !=None):
        anagramlst[j] -=1 
for values in anagramlst.values():
    if ( values != 0):
        status = "not matched"
print(status)



print(sorted(list(str1)) == sorted(list(str2)))
print("".join(sorted(str1)) == "".join(sorted(str2)))


## count number of charcter in string 

str="aaabbccc"
dict={}

for i in str:
    dict[i]=dict.get(i,0)+1

print(dict)


from collections import Counter

nlist = [1,1,1,1,2,3,3,3,3,4,4,4,4,5,6,7,8,8]
dictn={}
for n in nlist:
    dictn[n]=dictn.get(n,0)+1
print(dictn)
g=[i for i,f in dictn.items() if f > 2 ]
print(g)   


countsrs = Counter(nlist) 
f =[num for num,freq in countsrs.items() if freq > 3 ]
print(f)


print(max(nlist,key=nlist.count))
