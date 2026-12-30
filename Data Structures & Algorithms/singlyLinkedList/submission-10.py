class LinkedList:
    
    def __init__(self):
        self.next = None
        self.value = None
        self.head = None
    
    def get(self, index: int) -> int:
        if self.head is None:
            print("no head")
            return -1
        if index == 0:
            return self.head.value
            return True
        print(f"getting stuff. head is {self.head.value}")
        previousNode = self.head
        currentNode = self.head.next
        currentNodeIndex = 1
        
        while currentNodeIndex <= index:
            print(currentNode.value)
            # at the tail of the list; if still hasn't been found, return false
            if currentNodeIndex == index:
                return currentNode.value

            if currentNode.next is None:
                return -1
            
        
            previousNode = currentNode
            currentNode = currentNode.next
            currentNodeIndex += 1

    def insertHead(self, val: int) -> None:
        newHead = LinkedList()
        newHead.value = val
        newHead.next = self.head
        self.head = newHead
        print(f"new head value: {newHead.value}")

    def insertTail(self, val: int) -> None:
        newTail = LinkedList()
        newTail.value = val

        if self.head is None:
            self.head = newTail
            return

        currentNode = self.head
        while currentNode.next is not None:
            currentNode = currentNode.next

        currentNode.next = newTail

    def remove(self, index: int) -> bool:
        print(f"gonna remove shit at index {index}")
        if self.head is None:
            return False
        if index == 0:
            self.head = self.head.next
            return True
        print(f"head node: {self.head.value}")
        #print(f"next node: {self.head.next.value}")
        previousNode = self.head
        currentNode = self.head.next
        if self.head.next is None and index > 0:
            return False
        currentNodeIndex = 1
        
        while currentNodeIndex <= index:
            print(f"looping currentNodeIndex {currentNodeIndex}")
            #print(f"currentNode: {currentNode.value}")
            # at the tail of the list; if still hasn't been found, return false
           
            if currentNodeIndex == index:
                previousNode.next = currentNode.next
                return True

            if currentNode.next is None:
                print("next is None")
                return False
            
            
            previousNode = currentNode
            currentNode = currentNode.next
            currentNodeIndex += 1



    def getValues(self) -> List[int]:
        lst = []
        if self.head is None:
            return lst
        currentNode = self.head
        
        while currentNode.next is not None:
            print(f"now working with {currentNode.value}")
            lst.append(currentNode.value)
            currentNode = currentNode.next
        print(f"broke out with current: {currentNode.value}")
        lst.append(currentNode.value)
        return lst
