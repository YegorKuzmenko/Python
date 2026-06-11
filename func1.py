def max_3(arr):
    maxi = arr[0]
    for i in arr:
        if i > maxi:
            maxi = i  
    return maxi
            
numbers = [3, 7, 1, 9, 5]         
result = max_3(numbers)
print(result)

    
    
def maximum(a,b,c):
    if a > b and a > c: 
        return a
    if b > a and b > c: 
        return b
    if c > a and c >  b: 
        return c
        
        
a1 = 3
b1 = 4
c1 = 5
result1 = maximum(a1, b1, c1)
print(result1)

def glas(strocka):
    strocka = strocka.lower()
    pocet = 0
    for i in strocka:
        if i == "a" or i == "e" or i == "i" or i == "o" or i == "u":
            pocet += 1
    return pocet

name = "Book"
res = glas(name)
print(res)


def prostoe(a):
    for i in range(2, a):
        if a % i == 0:
            return False
    return True

print(prostoe(c1))
    