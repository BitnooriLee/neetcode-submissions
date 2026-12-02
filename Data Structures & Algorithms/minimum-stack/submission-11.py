class MinStack:
    # O(1)에 미니멈 -> heap
    # pop() 했을때 heap 관리 어떻게? 
    def __init__(self):
        self.stk = []
        self.mins = []

    def push(self, val: int) -> None:
        self.stk.append(val)  
        if not self.mins: 
            self.mins.append(val)
        else:
            self.mins.append(min(val,self.mins[-1]))

    def pop(self) -> None:
        self.stk.pop()
        self.mins.pop()

    def top(self) -> int:
        return self.stk[-1]
        

    def getMin(self) -> int:
        return self.mins[-1]
        
