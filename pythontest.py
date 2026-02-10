### merge two sorted list in python 
lst1=[1,2,3,4,5]
lst2=[2,3,6]
result = []

i,j=0,0
while i < len(lst1) and j < len(lst2):
    if(lst1[i] <= lst2[j]):
        result.append(lst1[i])
        i+=1
    else:
        result.append(lst2[j])
        j+=1

if i < len(lst1):
    result.extend(lst1[i:])
if j < len(lst2):
    result.extend(lst2[j:])
print(result)


##

from functools import reduce
print(list(map(lambda x: x**2,lst1)))
print(reduce(lambda x,y: x+y,lst1))
print(reduce(lambda x,y: x if x>y else y,lst1))


l = ["1,2024-03-03,{user_id=123,item_id=232}",
     "2,2024-05-06,{user_id=655,item_id=356,prod_id=234}"]

ndict={}
udict={}
def lineparser(l):
    n=l.strip("{}").split(",")
    for i in n:
        udict[i.split("=")[0]]=i.split("=")[1]
    return udict

for i in l:
    session_id,timestamp,payload =i.split(",",2)
    ndict["session_id"]=session_id
    ndict["timestamp"]=timestamp
    ndict.update(lineparser(payload))
    print(ndict)
    


b =[1,2,3,5,4,8,3]

a = sorted({x for x in b if x > 0})
if not a:
    print("next",1)

largest_missing = None
for i,j in zip(a,a[1:]):
    if (j-i) > 1:
        largest_missing=j-1

if largest_missing is not None:
    print("missing",largest_missing)
else:
    print("next",a[-1]+1)


## check palindrome :
s = "abcba" 
i = 0
j= len(s)-1
is_palindrome=True
while i <j:
    if s[i] != s[j]:
        is_palindrome=False
        break

    i+=1
    j-=1

print(is_palindrome)


## group word frequency 
import re
text = "Learn and practice, and learn to practice. Python is great, great for data tasks."
word_count={}
pattern=r'[^a-zA-Z]'
for word in text.split(" "):
    word=re.sub(pattern,"",word.lower())
    word_count[word]=word_count.get(word,0)+1

print(word_count)


         

