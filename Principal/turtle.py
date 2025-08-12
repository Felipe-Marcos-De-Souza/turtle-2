import turtle

# Classe base Figura
class Figura:
    def __init__(self, cor, tamanho, x, y):
        self.cor = cor
        self.tamanho = tamanho
        self.x = x
        self.y = y

    def desenhar(self):
        raise NotImplementedError("Este método deve ser sobrescrito pelas subclasses.")

    def tortuguita(self, t):
        t.penup()
        t.goto(self.x, self.y)
        t.color(self.cor)
        t.pendown()

# Subclasses específicas
class Quadrado(Figura):
    def desenhar(self):
        t = turtle.Turtle()
        self.tortuguita(t)
        for _ in range(4):
            t.forward(self.tamanho)
            t.left(90)

class Triangulo(Figura):
    def desenhar(self):
        t = turtle.Turtle()
        self.tortuguita(t)
        for _ in range(3):
            t.forward(self.tamanho)
            t.left(120)

class Circulo(Figura):
    def desenhar(self):
        t = turtle.Turtle()
        self.tortuguita(t)
        t.circle(self.tamanho)

class Hexagono(Figura):
    def desenhar(self):
        t = turtle.Turtle()
        self.tortuguita(t)
        for _ in range(6):
            t.forward(self.tamanho)
            t.left(60)

# Lista de figuras definidas automaticamente
figuras = [
    Quadrado("blue", 100, -200, 100),
    Triangulo("green", 80, 0, 100),
    Circulo("red", 50, 200, 100),
    Hexagono("purple", 70, -100, -100),
    Quadrado("orange", 60, 100, -100)
]

# Desenhar todas as figuras
for f in figuras:
    f.desenhar()

# Manter a janela aberta
turtle.done()
