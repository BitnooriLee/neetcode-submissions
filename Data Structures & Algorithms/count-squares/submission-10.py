class CountSquares:

    def __init__(self):
        self.cnt = defaultdict(int)
   
    def add(self, point: List[int]) -> None:
        # 그점이 몇개 dic 
        self.cnt[(point[0],point[1])] += 1

    def count(self, point: List[int]) -> int:
        count = 0 
        #x1,y1에 대해, x2-x1 = d, y2-y1 =d 인 x2,y2 x1,y2, x2,y1 이 있어야함 
        x1,y1 = point

        for (x2,y2), c in self.cnt.items():
            if x1 != x2 or y1 == y2: #x는 같고, y는 다른점을 찾고있음 
                continue
            d = y1-y2 
                
            count += c*self.cnt.get(((x1-d),y2),0)*self.cnt.get(((x1-d,y1)),0)
            count += c*self.cnt.get(((x1+d),y2),0)*self.cnt.get(((x1+d,y1)),0)
                
        return count