class TimeMap:
    #search, 값중 작거나 같은것 중에 큰 것. logN binary search? ㅇㅇㅇxxx 중 오른쪽 
    # 범위 밖으로 나가는 것 1,4 timestamp 5로 해보기 
    # 길이가 2개일때, l=m이 되서 무한루프가 됨 

    def __init__(self):
        #timestamp increasing 
        self.dic = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.dic[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        arr = self.dic.get(key)
        res = ""
        
        l,r = 0, len(self.dic[key])-1
        while(l<=r):
            m = (r - l)//2 + l 
            if arr[m][0] <= timestamp:
                l = m + 1 
                res = arr[m][1] #해당하는걸 일단 저장해 놓는다, 해당하는 경우에 계속 더 큰 쪽을 탐색함
            else:
                r = m - 1
        return res 

        
