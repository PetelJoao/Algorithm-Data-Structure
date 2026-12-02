from node import Node

class LinkedList:
    def __init__(self):
        self.head = None
        self.count = 0

    def adicionar(self, element):
        if self.head:
            iterator = self.head
            while iterator.next:
                iterator = iterator.next
            iterator.next = Node(element)
        else:
            self.head = Node(element)
        self.count += 1

    def delete_head(self):
        if self.count == 0:
            return None
        removed = self.head
        self.head = removed.next
        self.count -= 1
        return removed.data

    def delete(self, pos):  
        if pos < 1 or pos > self.count:
            return None
        if pos == 1:
            return self.delete_head()      
        iterator = self.head
        for i in range(pos - 2):          
            iterator = iterator.next
        removed = iterator.next
        iterator.next = removed.next
        self.count -= 1
        return removed.data

    def delete_last(self):
        return self.delete(self.count)   

    def present(self):
        if self.count == 0:
            print("Lista vazia")
            return
        e = self.head
        while e:
            print(f"dado: {e.data}")
            e = e.next


estudantes = LinkedList()
for i in range(4):
    estudantes.adicionar(i)

print(estudantes.delete(2))       
estudantes.present()              
print(estudantes.delete_last())   
print(estudantes.delete(99))      