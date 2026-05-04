class Livro:
    def __init__(self, titulo, autor, ano,id=None):
        self.__id = id
        self.__titulo = titulo
        self.__autor = autor
        self.__ano = ano

    @property
    def id(self):
        return self.__id
    @property
    def titulo(self):
        return self.__titulo
    @titulo.setter
    def titulo(self,novo):
        if len(novo) < 2:
            print('Titulo invalido')
        else:
            self.__titulo= novo

    @property
    def autor(self):
        return self.__autor

    @property
    def ano(self):
        return self.__ano

    def exibir (self):
        print(f"["self.__id"] {self.__titulo} - {self.__-autor} ({self>__ano})")


    @staticmethod
    def categoria_padrao():
        return "Literatura"
    
   