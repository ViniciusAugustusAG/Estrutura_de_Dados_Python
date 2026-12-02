"""
Usando uma lista encadeada para simular e armazenar dados de um sistema de uma biblioteca.

A biblioteca cataloga livros diversos, cada um com seu devido código numérico único, título, autor, editora, ano de publicação e disponibilidade.

Um usuário do sistema deve ser capaz de:
    # Buscar um  livro pelo seu código ou pelo seu título.
    # Adiconar livros à coleção da biblioteca.
    # Colocar e tirar livros de disponibilidade.
    # Deletar livros com base em seu código único.
"""

#Objeto Livro
class Livro:
    def __init__(self, ID, title, edit, ano, disponibilidade):
        self.ID = ID
        self.title = title 
        self.edit = edit
        self.ano = ano
        self.disponibilidade = disponibilidade

class Node:
    def __init__(self, livro):
        self.data = livro
        self.next = None

class ListaEncadeada:
    def __init__(self):
        self.head = None

    # Adiconar livros à coleção da biblioteca.
    def AddLivro (self, livro):
        novo_no = Node(livro)

        if self.head == None: #Em caso de lista vazia
            self.head = novo_no
            return True
        
        elif novo_no.data.ID < self.head.data.ID: #inserção no início
            novo_no.next = self.head
            self.head = novo_no
            return True
        
        else: #Caso lista esteja preenchida e novo_no.data.ID for maior que o da cabeça
            aux = self.head
            while aux.next.data.ID < novo_no.data.ID and aux.next.data != None:
                aux = aux.next

            novo_no.next = aux.next
            aux.next = novo_no
            return True

    # Deletar livros com base em seu código único.
    def RemoveLivro (self, codigo):
        if self.head == None: #Lista vazia
            return False
        elif self.head.data.ID == codigo: #Remoção da cabeça
            aux = self.head
            self.head = self.head.next
            aux = None
            return True

        aux = self.head
        while aux.next != None: #Busca pelo livro
            if aux.next.data.ID != codigo:
                remove = aux.next
                aux.next = aux.next.next
                remove = None
                return True
            else:
                aux = aux.next
        else:
            return False
                    
    # Buscar um  livro pelo seu código ou pelo seu título.
    def BuscaLivro (self, codigo, titulo):
        if self.head == None:
            return None
        elif self.head.data.id == codigo or self.head.data.title == titulo:
            return self.head.data

        aux = self.head
        while aux.next != None:
            if aux.next.data.ID == codigo or aux.next.data.title == titulo:
                return aux.next.data
            else:
                aux = aux.next
        else:
            return None
        
    # Colocar e tirar livros de disponibilidade
    def AlterDisponivel (self, codigo):
        if self.head == None: #Lista vaiza
            return False
        elif self.head.data.ID == codigo: #Encontrar na cabeça
            self.head.data.disponibilidade = not self.head.data.disponibilidade
            return True
        else: #Encontrar pelo corpo
            aux = self.head
            while aux.next != None:
                if aux.next.data.ID == codigo: #Encontrou o elemento
                    aux.next.data.disponibilidade = not aux.next.data.disponibilidade
                    return True
                else:
                    aux = aux.next
            else:#elemento não está na lista
                return False


def main():
    print()