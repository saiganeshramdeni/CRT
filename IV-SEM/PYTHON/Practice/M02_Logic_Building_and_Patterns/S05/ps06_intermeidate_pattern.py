

'''Intermediante patterns
1. Pyramid
n = 4
Output:
   *
  * *
 * * *
* * * *

2. Inverted Pyramid
n=4
Output:
* * * *
 * * *
  * *
   *

3. Diamond
n=4
Output:
   *
  * *
 * * *
* * * *
 * * *
  * *
   *
4. Number Pyramid
n=4
Output:
   1
  1 2
 1 2 3
1 2 3 4

5. Palindrome Pattern
n=4
Output:
1
212
32123
4321234

6. Reverse Number Triangle
n=4
Output:
1 2 3 4
1 2 3
1 2
1

7. Binary Triangle
n=4
Output:
1
0 1
1 0 1
0 1 0 1

8. Cross Pattern
n=5
Output:
*       *
  *   *
    *
  *   *
*       *

9. Hollow Diamond
n=4
Output:
   *
  * *
 *   *
*     *
 *   *
  * *
   *

10. Hollow Pyramid
n=4
Output:
   *
  * *
 *   *
*******
'''
'''
#traditional

li = [1,2,3,4,5]
#output = [1,4,9,16,25]
res = []
for i in li:
    res.append(i**2)
print(res)
#modern
ans = [i**2 for i in li]
print(ans)


    '''

'''  
//even nums

#traditional
li = [1,2,3,4,5]
res = []
for i  in li:
    if i%2 ==0:
        res.append(i)
print(res)


#if we have if after for loop we can directly write it beside th if
#modern

ans =[i for i in li if i%2 ==0 ]
print(ans)

'''

''' 

#traditional

print(" * "*5)
li = ['a','b','c'] #'abc'
res  = ""
for ch in li:
    res = ress + ch + " "
print(res)


#modern
print("@".join(li))
'''

''' 
#pyramid
n = 4
output:
      *
    *   *
  *   *   *
*   *   *   *
n = int(input())
for  i in range(1,n+1):
      print(" "*(n - i) + "* "*i)


'''
''' 

#inverted pyramid

n = int(input())
for i in range(n,0,-1):
    print(" "*(n - i) + "* "*i)
'''

'''
#diamond
n = int(input())
for  i in range(1,n):
      print(" "*(n - i) + "* "*i)
for i in range(n,0,-1):
    print(" "*(n - i) + "* "*i)

    or
n = int(input())
for  i in range(1,n+1):
      print(" "*(n - i) + "* "*i)
for i in range(n-1,0,-1):
    print(" "*(n - i) + "* "*i)


'''

'''  
# num pyramid

n = int(input())
for i in range(1 ,n+1):
    print(" "*(n - i) +" ".join([str[j] for j in range(1,i+1)]))

      1
    1   2
  1   2   3
1   2   3   4     
  
'''
'''

#palindrome
#traditional
n = int(input("Enter number of rows: "))

for i in range(1, n + 1):
    # Print spaces
    for s in range(n - i):
        print(" ", end="")

    # Print increasing numbers
    for j in range(1, i + 1):
        print(j, end="")

    # Print decreasing numbers
    for j in range(i - 1, 0, -1):
        print(j, end="")

    print()
#modern
n = int(input())

for i in range(1, n + 1):
    print(" " * (n - i), end="")          # spaces
    print("".join(str(j) for j in range(1, i + 1)), end="")   # 1 to i
    print("".join(str(j) for j in range(i - 1, 0, -1)))       

    '''
''' 
#binary triangle
  #traditional
  n = int(input("Enter rows: "))

for i in range(1, n + 1):
    # Increasing binary
    for j in range(1, i + 1):
        print(j % 2, end="")

    # Decreasing binary
    for j in range(i - 1, 0, -1):
        print(j % 2, end="")

    print()

    #modern
    n = int(input("Enter rows: "))

for i in range(1, n + 1):
    print("".join(str(j % 2) for j in range(1, i + 1)) +
          "".join(str(j % 2) for j in range(i - 1, 0, -1)))

'''
