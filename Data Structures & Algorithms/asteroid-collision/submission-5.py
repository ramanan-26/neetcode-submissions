class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        res = []

        for asteroid in asteroids:
            isAlive = True
            while res and asteroid < 0  and res[-1] > 0:
                if res[-1] == abs(asteroid):
                    isAlive = False
                    res.pop()
                    break
                        
                elif res[-1] < abs(asteroid):
                    res.pop()
                    continue
                
                else:
                    isAlive = False
                    break
                
            if isAlive:
                res.append(asteroid)
        return res
        