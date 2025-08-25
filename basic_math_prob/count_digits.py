#https://www.geeksforgeeks.org/problems/count-digits5716/1


def evenlyDivides(self, n):
        # code here
        
        if n == 0:
            return 1
            
        temp = n
        count = 0
        
        
        # 2446, checking whether temp value reaches in a way 244, 24, 2, 0
        while temp != 0:
            
            # for conditions like, temp = 20, where % 10 is 0, needs to be skipped and  update temp value as 2
            if temp % 10 == 0:
                temp = temp // 10
                continue
            
            # for 2446 case, 2446 % (6) == 0, count increased or not increased. And temp valyue updated to 244 using floor division
            if n % (temp % 10) == 0:
                    count += 1 
            temp = temp // 10
        
        return count

print(evenlyDivides(2446))
print(evenlyDivides(20))
