from produtos import Produto
class Carrinho:
    produtos = []
    total = 0


def main():
    p1 = Produto("Caderno", 20.0)
    p2 = Produto("Lapis", 1.50)
    p3 = Produto("Caneta", 1.50)
    p4 = Produto("Borracha", 2.0)
    c1 = Carrinho()
    c1.Produtos.append(p1)
    c1.Produtos.append(p2)
    c1.Produtos.append(p3)
    c1.Produtos.append(p4)
    
    for item in c1.produtos:
        print(item.nome)
main()  