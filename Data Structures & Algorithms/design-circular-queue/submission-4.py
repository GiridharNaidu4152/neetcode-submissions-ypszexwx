class MyCircularQueue:

    def __init__(self, k: int):
        self.array_size=k
        self.array=[None]*k
        self.front=-1
        self.rear=-1
        self.count=0

    def enQueue(self, value: int) -> bool:
        if self.front==-1:
            self.front=0
            self.rear=0
            self.array[self.rear]=value
            self.count+=1
            return True
        if self.front==(self.rear+1)%self.array_size:
            return False
        else:
            self.rear=(self.rear+1)%self.array_size
            self.array[self.rear]=value
            self.count+=1
            return True
        
    def deQueue(self) -> bool:
        if self.front==-1:
            return False
        if self.front==self.rear:
            self.rear=-1
            self.front=-1
            self.count=0
            return True
        else:
            self.front=(self.front+1)%self.array_size
            self.count-=1
            return True

    def Front(self) -> int:
        if self.front==-1:
            return -1
        else:
            return self.array[self.front]

    def Rear(self) -> int:
        if self.rear==-1:
            return -1
        else:
            return self.array[self.rear]
        

    def isEmpty(self) -> bool:
        if self.front==-1:
            return True
        else:
            return False

    def isFull(self) -> bool:
        if self.count==self.array_size:
            return True
        else:
            return False
            
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()