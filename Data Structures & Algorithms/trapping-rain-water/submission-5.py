class Solution:
    def trap(self, height: List[int]) -> int:

        #use two pointers
        #left must be less than right so we know its bound by it (r-=1)
        #left shouldnt start with 0
        #if equal move right
        #while check left res (if height[l]>height[l+1] add to res) else +1
        #while check right res (if height[r]>height[r-1]add to res) else -1

        l = 0
        r = len(height)-1

        leftres = 0
        rightres = 0

        while l < r:
            while l < r and height[l] <= 0:
                l += 1
            while l < r and height[r] <= 0:
                r -= 1
            
            if height[l] <= height[r]:
                x=1
                while l+x < r and height[l]>height[l+x]  :
                    leftres +=  height[l]-height[l+x]
                    x += 1
                l += x
            
            else:
                y=1
                while r-y> l and height[r]>height[r-y]:
                    rightres += height[r]-height[r-y]
                    y += 1
                r -= y

        return leftres+rightres

        # Input: height = [0,2,0,3,1,0,1,3,2,1]
        # l=3, r=3, x=1,y=4, res=9, output=0
             

