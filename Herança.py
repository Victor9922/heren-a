class Livro:
    def __init__(self, titulo, autores, editora, isbn, num_paginas):
        self.titulo = titulo
        self.autores = autores
        self.editora = editora
        self.isbn = isbn
        self.num_paginas = num_paginas
    
    def display_details(self):
        print("Detalhes do Livro:")
        print(f"Título: {self.titulo}")
        print(f"Autor(es): {', '.join(self.autores)}")
        print(f"Editora: {self.editora}")
        print(f"ISBN: {self.isbn}")
        print(f"Número de páginas: {self.num_paginas}")
        print("-" * 40)


class Revista:
    def __init__(self, titulo, autores, editora, issn, volume, numero):
        self.titulo = titulo
        self.autores = autores
        self.editora = editora
        self.issn = issn
        self.volume = volume
        self.numero = numero
    
    def display_details(self):
        print("Detalhes da Revista:")
        print(f"Título: {self.titulo}")
        print(f"Autor(es): {', '.join(self.autores)}")
        print(f"Editora: {self.editora}")
        print(f"ISSN: {self.issn}")
        print(f"Volume: {self.volume}, Número: {self.numero}")
        print("-" * 40)


class Jornal:
    def __init__(self, titulo, autores, editora, data_publicacao, cidade):
        self.titulo = titulo
        self.autores = autores
        self.editora = editora
        self.data_publicacao = data_publicacao
        self.cidade = cidade
    
    def display_details(self):
        print("Detalhes do Jornal:")
        print(f"Título: {self.titulo}")
        print(f"Autor(es): {', '.join(self.autores)}")
        print(f"Editora: {self.editora}")
        print(f"Data de publicação: {self.data_publicacao}")
        print(f"Cidade: {self.cidade}")
        print("-" * 40)


# Testando as classes
if __name__ == "__main__":
    # Criando objetos de cada tipo
    livro = Livro(
        titulo="Python para Iniciantes",
        autores=["John Smith", "Maria Silva"],
        editora="Tech Books",
        isbn="978-1234567890",
        num_paginas=350
    )
    
    revista = Revista(
        titulo="Ciência Moderna",
        autores=["Carlos Eduardo", "Ana Paula"],
        editora="Publicações Científicas",
        issn="1234-5678",
        volume=15,
        numero=3
    )
    
    jornal = Jornal(
        titulo="Diário da Cidade",
        autores=["Redação"],
        editora="Grupo Jornalístico ABC",
        data_publicacao="15/08/2023",
        cidade="São Paulo"
    )
    
    # Exibindo os detalhes
    livro.display_details()
    revista.display_details()
    jornal.display_details()