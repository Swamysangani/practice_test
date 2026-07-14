"""Describe a method for performing a card shuffle of a list of 
2n elements,by converting it into two lists. A card shuffle 
is a permutation where a list L is cut into two lists, L1 and L2, 
where L1 is the first half of L and L2 is the second half of L, 
and then these two lists are merged into one by taking
the first element in L1, then the first element in L2, 
followed by the second element in L1, the second element in 
L2, and so on."""

l = [1,3,5,7,9,11,13,15,17,19,21,23,25]
n = len(l)
l1 = []
l2 = []
for i in range(n//2):
    l1.append(l[i])
for i in range(n//2, n):
    l2.append(l[i])
list1 = []
for i in range(len(l2)):
    if i < len(l1):
        list1.append(l1[i])
    list1.append(l2[i])
print(list1)

def card_shuffle(lst):
    n=len(lst)//2
    shuffled=[]
    for i in range(n):
        shuffled.append(lst[i])
        shuffled.append(lst[n+i])
    return shuffled
cards = [1, 2, 3, 4, 5, 6, 7, 8]
print(card_shuffle(cards))







