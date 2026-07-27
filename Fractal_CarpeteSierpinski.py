#Alunas: Caroline Noronha e Suyara Rodrigues

import tkinter as tk

class CarpeteSierpinski:
    # inicialização da janela
    def __init__(self, mestre):
        self.mestre = mestre
        self.mestre.title("Carpete de Sierpinski")
        self.canvas = tk.Canvas(self.mestre, width=600, height=600, bg="white")
        self.canvas.pack()
        self.nivel = 0
        self.desenhar_carpete_sierpinski(0, 0, 600, self.nivel)

        # detectar a tecla Enter
        self.mestre.bind("<Return>", self.proximo_nivel)
        print("Pressione Enter para avançar o nível do fractal (máximo: nível 6)")

    def desenhar_carpete_sierpinski(self, x, y, tamanho, nivel):
        # caso base
        if tamanho < 1:
            return

        if nivel == 0:
            self.canvas.create_rectangle(x, y, x + tamanho, y + tamanho, fill="blue")
            self.canvas.create_rectangle(x + tamanho / 3, y + tamanho / 3, x + 2 * tamanho / 3, y + 2 * tamanho / 3, fill="white")
        else:
            # divide em 9 partes e chama função recursivamente
            novo_tamanho = tamanho / 3
            for i in range(3):
                for j in range(3):
                    if i == 1 and j == 1:
                        # preenche o do meio com branco
                        self.canvas.create_rectangle(x + novo_tamanho, y + novo_tamanho, x + 2 * novo_tamanho, y + 2 * novo_tamanho, fill="white")
                    else:
                        # chamada recursiva
                        self.desenhar_carpete_sierpinski(x + i * novo_tamanho, y + j * novo_tamanho, novo_tamanho, nivel - 1)

    def proximo_nivel(self, event):
        if self.nivel < 6:
            self.nivel += 1
            self.canvas.delete("all")
            self.desenhar_carpete_sierpinski(0, 0, 600, self.nivel)
            print(f"Nível {self.nivel} - Pressione Enter para avançar para o próximo nível")
        else:
            print("Nível máximo atingido (6). Não há mais níveis visíveis.")

if __name__ == "__main__":
    root = tk.Tk()
    app = CarpeteSierpinski(root)
    root.mainloop()
