#primeiro definir classe node
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None 

#is_empty' é um método que verifica se a lista encadeada está vazia, ou seja, se o ponteiro 'head' é None. 
 #Se 'head' for None, significa que não há nós na lista, e o método retorna True. 
 #Caso contrário, retorna False, 
 #indicando que a lista contém pelo menos um nó.

    def is_empty(self):
        return self.head is None

    #inserir um novo nó no início da lista    
    def insert_beginning(self, data): 
        n_node = Node(data) 
        n_node.next = self.head
        self.head = n_node
    
    #inserir um novo nó no final da lista
    def insert_end(self, data):
        n_node = Node(data) #cria um novo nó com o dado fornecido

        if not self.head: #se a lista estiver vazia, o novo nó se torna o head da lista
            self.head = n_node 
            return

        current = self.head
        while current.next: #percorrer a lista até o último nó, verificando se o próximo nó existe
            current = current.next #atualiza o ponteiro current para o próximo nó

        current.next = n_node #o próximo nó do último nó é atualizado para o novo nó, inserindo-o no final da lista
    
#####################################
    def remove(self, data):
       node = self.head
       previous = None
       find = False 
        
       while node:
            if node.data == data:
                if previous is None:   # se for o primeiro nó
                    self.head = node.next
                else:
                    previous.next = node.next # se for um nó intermediário ou o último nó, o próximo nó do nó anterior é atualizado para o próximo nó do nó atual, removendo-o da lista
                find = True
                break

            previous = node
            node = node.next

       return find
    
    #buscar um elemento na lista
    def search(self, data):
        node = self.head

        while node:
            if node.data == data: #se o dado do nó atual for igual ao dado procurado, a função retorna True, indicando que o elemento foi encontrado na lista
                return True #se o dado do nó atual for diferente do dado procurado, a função continua percorrendo a lista, atualizando o ponteiro node para o próximo nó
            node = node.next #se a função percorre toda a lista sem encontrar o elemento, ela

        return False

    #imprimir os elementos da lista
    def print_list(self):
        node = self.head #inicia o ponteiro node no início da lista, apontando para o nó head
        while node: #enquanto o ponteiro node não for None, ou seja, enquanto houver nós na lista, a função imprime o dado do nó atual usando print(node.data) e atualiza o ponteiro node para o próximo nó usando node = node.next.
            print(node.data)
            node = node.next #se a função percorre toda a lista, ou seja, quando o ponteiro node se torna None, ela imprime 'None' para indicar o final da lista.
        print('None')
    
    #calcular o tamanho da lista
    def size(self):
        count = 0 
        node = self.head #inicia o ponteiro node no início da lista, apontando para o nó head
        while node: #enquanto o ponteiro node não for None, ou seja, enquanto houver nós na lista, a função incrementa o contador count em 1 usando
            count += 1 #atualiza o ponteiro node para o próximo nó usando node = node.next.
            node = node.next #se a função percorre toda a lista, ou seja, quando o ponteiro node se torna None, ela retorna o valor do contador count, que representa o número total de nós na lista.
        return count

# Exemplo de uso

lista = LinkedList()

lista.insert_beginning(10)
lista.insert_beginning(5)
lista.insert_end(10)
lista.insert_end(20)

lista.print_list() 

print( 'Tamanho da lista:', lista.size())  # Saída: Tamanho da lista: 4

print('Buscar 10:', lista.search(10))  # Saída: buscar 10: verdadeiro

lista.remove(10)
lista.print_list()  

print('Lista vazia:', lista.is_empty())  # Saída: lista vazia: falso