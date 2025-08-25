def getLastDigit(a, b):
        # code here 
        
        #return pow(int(a),int(b)) % 10
        
       
        if b == "0":
            return 1 
          
        last_digit = int(a[-1])
        
        if last_digit in [0,1,5,6]:
            return last_digit
            
        
        cycles = {
            2: [2,4,8,6],
            3: [3,9,7,1],
            4: [4,6],
            7: [7,9,3,1],
            8: [8,4,2,6],
            9: [9,1]
        }
        
        cycle = cycles[last_digit]
        
        rem = 0
        
        for digit in b:
            rem = ((rem * 10) + int(digit)) % len(cycle)
        
        
        if rem == 0:
            return cycle[-1]
        else:
            return cycle[rem-1]

if __name__ == "__main__":
  print(getLastDigit("3","4"))
  print(getLastDigit("3", "10"))
