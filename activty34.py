# Input a 4digit number
num = input("Enter a 4 digit number: ") 

if len(num) == 4:
    mid = len(num) // 2
    midOne = int(num [mid - 1]) 
    midTwo = int(num[mid]) 

# Calculate and display the product
    print (f"\nproduct of mid digits({midOne} * {midTwo}) = ({midOne * midTwo})") 
else:
    print("\nIt's not a digit number! try again") 
