def calculate_factorial(n):
    
    #Initalize factorial to 1 
    factorial = 1
    
    # Iterate over the range of numbers from 1 to n
    for i in range(1,n+1):
        #Multiply factorial by the current number
         factorial *=i 
         
    #return the calculate factorial
    return factorial
    
#Test the funtion
print(calculate_factorial(5))
#Expected Output :120