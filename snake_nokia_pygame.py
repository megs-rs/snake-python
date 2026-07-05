#!/usr/bin/env python3
"""
Snake Nokia - Versão Pygame
Gráfica, com cabeça direcional
"""

import pygame
import random
import sys

# Cores Nokia (verde fosforescente)
NOKIA_BG = (155, 188, 15)      # Fundo verde claro
NOKIA_DARK = (48, 98, 48)      # Verde escuro
NOKIA_BLACK = (15, 56, 15)     # Quase preto
NOKIA_LIGHT = (196, 207, 161)  # Verde mais claro

# Configurações
LARGURA = 320
ALTURA = 240
TAMANHO_BLOCO = 16
FPS = 8

class SnakeGame:
    def __init__(self):
        pygame.init()
        self.tela = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption("Snake Nokia 🐍")
        self.relogio = pygame.time.Clock()
        self.fonte = pygame.font.Font(None, 24)
        self.fonte_grande = pygame.font.Font(None, 36)
        self.reset()
        
    def reset(self):
        """Reseta o jogo"""
        # Posição inicial (centro)
        centro_x = (LARGURA // TAMANHO_BLOCO) // 2
        centro_y = (ALTURA // TAMANHO_BLOCO) // 2
        
        self.cobra = [
            (centro_x, centro_y),
            (centro_x - 1, centro_y),
            (centro_x - 2, centro_y)
        ]
        self.direcao = 'RIGHT'
        self.pontos = 0
        self.comida = self.nova_comida()
        self.game_over = False
        
    def nova_comida(self):
        """Gera nova comida em posição válida"""
        max_x = LARGURA // TAMANHO_BLOCO
        max_y = ALTURA // TAMANHO_BLOCO
        
        while True:
            x = random.randint(0, max_x - 1)
            y = random.randint(0, max_y - 1)
            if (x, y) not in self.cobra:
                return (x, y)
    
    def desenhar_cabeca(self, x, y, direcao):
        """Desenha cabeça direcional"""
        px = x * TAMANHO_BLOCO
        py = y * TAMANHO_BLOCO
        centro = TAMANHO_BLOCO // 2
        
        # Corpo base da cabeça
        pygame.draw.rect(self.tela, NOKIA_BLACK, 
                        (px + 2, py + 2, TAMANHO_BLOCO - 4, TAMANHO_BLOCO - 4))
        
        # Olhos (posição muda conforme direção)
        olho_raio = 2
        if direcao == 'RIGHT':
            pygame.draw.circle(self.tela, NOKIA_LIGHT, (px + 10, py + 5), olho_raio)
            pygame.draw.circle(self.tela, NOKIA_LIGHT, (px + 10, py + 11), olho_raio)
        elif direcao == 'LEFT':
            pygame.draw.circle(self.tela, NOKIA_LIGHT, (px + 6, py + 5), olho_raio)
            pygame.draw.circle(self.tela, NOKIA_LIGHT, (px + 6, py + 11), olho_raio)
        elif direcao == 'UP':
            pygame.draw.circle(self.tela, NOKIA_LIGHT, (px + 5, py + 6), olho_raio)
            pygame.draw.circle(self.tela, NOKIA_LIGHT, (px + 11, py + 6), olho_raio)
        elif direcao == 'DOWN':
            pygame.draw.circle(self.tela, NOKIA_LIGHT, (px + 5, py + 10), olho_raio)
            pygame.draw.circle(self.tela, NOKIA_LIGHT, (px + 11, py + 10), olho_raio)
    
    def desenhar_corpo(self, x, y):
        """Desenha parte do corpo"""
        px = x * TAMANHO_BLOCO
        py = y * TAMANHO_BLOCO
        pygame.draw.rect(self.tela, NOKIA_DARK,
                        (px + 2, py + 2, TAMANHO_BLOCO - 4, TAMANHO_BLOCO - 4))
    
    def desenhar_comida(self, x, y):
        """Desenha comida"""
        px = x * TAMANHO_BLOCO
        py = y * TAMANHO_BLOCO
        centro_x = px + TAMANHO_BLOCO // 2
        centro_y = py + TAMANHO_BLOCO // 2
        pygame.draw.circle(self.tela, NOKIA_BLACK, (centro_x, centro_y), 4)
    
    def mover(self):
        """Move a cobra"""
        cabeca_x, cabeca_y = self.cobra[0]
        
        if self.direcao == 'UP':
            nova = (cabeca_x, cabeca_y - 1)
        elif self.direcao == 'DOWN':
            nova = (cabeca_x, cabeca_y + 1)
        elif self.direcao == 'LEFT':
            nova = (cabeca_x - 1, cabeca_y)
        else:  # RIGHT
            nova = (cabeca_x + 1, cabeca_y)
        
        max_x = LARGURA // TAMANHO_BLOCO
        max_y = ALTURA // TAMANHO_BLOCO
        
        # Colisão com paredes
        if nova[0] < 0 or nova[0] >= max_x or nova[1] < 0 or nova[1] >= max_y:
            self.game_over = True
            return
        
        # Colisão com próprio corpo
        if nova in self.cobra:
            self.game_over = True
            return
        
        self.cobra.insert(0, nova)
        
        # Comeu comida?
        if nova == self.comida:
            self.pontos += 10
            self.comida = self.nova_comida()
        else:
            self.cobra.pop()
    
    def desenhar(self):
        """Desenha tudo"""
        self.tela.fill(NOKIA_BG)
        
        # Desenha comida
        self.desenhar_comida(self.comida[0], self.comida[1])
        
        # Desenha corpo (exceto cabeça)
        for parte in self.cobra[1:]:
            self.desenhar_corpo(parte[0], parte[1])
        
        # Desenha cabeça direcional
        self.desenhar_cabeca(self.cobra[0][0], self.cobra[0][1], self.direcao)
        
        # Pontuação
        texto = self.fonte.render(f'PTS: {self.pontos}', True, NOKIA_BLACK)
        self.tela.blit(texto, (10, 10))
        
        pygame.display.flip()
    
    def tela_game_over(self):
        """Tela de game over"""
        self.tela.fill(NOKIA_BG)
        
        titulo = self.fonte_grande.render('GAME OVER', True, NOKIA_BLACK)
        pontos = self.fonte.render(f'Pontos: {self.pontos}', True, NOKIA_BLACK)
        reiniciar = self.fonte.render('Pressione R para reiniciar', True, NOKIA_DARK)
        sair = self.fonte.render('Pressione ESC para sair', True, NOKIA_DARK)
        
        self.tela.blit(titulo, (LARGURA//2 - titulo.get_width()//2, 80))
        self.tela.blit(pontos, (LARGURA//2 - pontos.get_width()//2, 120))
        self.tela.blit(reiniciar, (LARGURA//2 - reiniciar.get_width()//2, 160))
        self.tela.blit(sair, (LARGURA//2 - sair.get_width()//2, 190))
        
        pygame.display.flip()
    
    def rodar(self):
        """Loop principal"""
        rodando = True
        while rodando:
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    rodando = False
                
                if evento.type == pygame.KEYDOWN:
                    if self.game_over:
                        if evento.key == pygame.K_r:
                            self.reset()
                        elif evento.key == pygame.K_ESCAPE:
                            rodando = False
                    else:
                        # Controles (proteção contra meia-volta)
                        if evento.key == pygame.K_UP and self.direcao != 'DOWN':
                            self.direcao = 'UP'
                        elif evento.key == pygame.K_DOWN and self.direcao != 'UP':
                            self.direcao = 'DOWN'
                        elif evento.key == pygame.K_LEFT and self.direcao != 'RIGHT':
                            self.direcao = 'LEFT'
                        elif evento.key == pygame.K_RIGHT and self.direcao != 'LEFT':
                            self.direcao = 'RIGHT'
                        elif evento.key == pygame.K_ESCAPE:
                            rodando = False
            
            if not self.game_over:
                self.mover()
                self.desenhar()
            else:
                self.tela_game_over()
            
            self.relogio.tick(FPS)
        
        pygame.quit()

if __name__ == '__main__':
    jogo = SnakeGame()
    jogo.rodar()
