s = "Hello"
rev_string = s[-1::-1]
print(rev_string)



class Solution: 
    def reverseString(self, s):
        #your code goes here
        left, right = 0, len(s) - 1
        while left < right:
            s[left], s[right] = s[right], s[left]

            left += 1
            right -= 1        