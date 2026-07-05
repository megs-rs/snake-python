# Especificação Técnica — Snake Nokia

## 1. Visão Geral

Jogo da cobrinha no estilo Nokia 3310, implementado em Python puro com Pygame.
Tela de 320×240 px, grade de 16×16 px (20×15 blocos), rodando a 8 FPS.

## 2. Arquitetura

Classe única `SnakeGame` que encapsula todo o estado e lógica do jogo.

### 2.1 Constantes

| Constante | Valor | Descrição |
|---|---|---|
| `NOKIA_BG` | `(155, 188, 15)` | Verde claro de fundo |
| `NOKIA_DARK` | `(48, 98, 48)` | Verde escuro (corpo) |
| `NOKIA_BLACK` | `(15, 56, 15)` | Quase preto (cabeça, comida, texto) |
| `NOKIA_LIGHT` | `(196, 207, 161)` | Verde mais claro (olhos) |
| `LARGURA` | `320` | Largura da janela em px |
| `ALTURA` | `240` | Altura da janela em px |
| `TAMANHO_BLOCO` | `16` | Tamanho do bloco da grade em px |
| `FPS` | `8` | Atualizações por segundo |

### 2.2 Estruturas de Dados

- **`self.cobra`**: `list[tuple[int, int]]` — coordenadas (x, y) de cada segmento, sendo `[0]` a cabeça.
- **`self.direcao`**: `str` — `'UP' | 'DOWN' | 'LEFT' | 'RIGHT'`.
- **`self.comida`**: `tuple[int, int]` — posição atual da comida.
- **`self.pontos`**: `int` — pontuação acumulada.
- **`self.game_over`**: `bool` — estado de fim de jogo.

### 2.3 Métodos

| Método | Descrição |
|---|---|
| `__init__()` | Inicializa Pygame, janela, clock e fontes; chama `reset()`. |
| `reset()` | Posiciona cobra no centro (3 segmentos, direita), zera pontos, gera comida. |
| `nova_comida()` | Sorteia posição aleatória não ocupada pela cobra. |
| `desenhar_cabeca(x, y, direcao)` | Renderiza a cabeça com olhos direcionais. |
| `desenhar_corpo(x, y)` | Renderiza um segmento do corpo. |
| `desenhar_comida(x, y)` | Renderiza a comida (círculo preto). |
| `mover()` | Calcula nova posição da cabeça, verifica colisões, insere novo segmento, remove cauda se não comeu. |
| `desenhar()` | Renderiza todos os elementos e a pontuação. |
| `tela_game_over()` | Tela preta com "GAME OVER", pontuação e instruções. |
| `rodar()` | Loop principal: processa eventos, chama `mover()`/`desenhar()` ou `tela_game_over()`, controla FPS. |

## 3. Regras do Jogo

### 3.1 Movimento

- A cobra move-se um bloco por tick na direção atual.
- A cabeça não pode inverter 180° (ex.: `RIGHT` → `LEFT` é bloqueado).

### 3.2 Colisão

- **Parede**: se a nova cabeça sair dos limites `[0, max_x)` ou `[0, max_y)`, `game_over = True`.
- **Auto-colisão**: se a nova cabeça ocupar posição de qualquer segmento do corpo, `game_over = True`.

### 3.3 Comida

- Gerada aleatoriamente em posição não ocupada pela cobra.
- Quando a cabeça atinge a comida, a pontuação aumenta em 10 e a cobra cresce (a cauda não é removida naquele tick).
- Um novo item é gerado imediatamente.

### 3.4 Game Over

- O jogo congela na tela de Game Over.
- **R**: reseta o jogo.
- **ESC**: fecha o jogo.

## 4. Renderização

### 4.1 Paleta Nokia

```
Fundo:     ██ BBC40F (155, 188, 15)
Corpo:     ██ 306230 (48, 98, 48)
Cabeça:    ██ 0F380F (15, 56, 15)
Olhos:     ██ C4CFA1 (196, 207, 161)
```

### 4.2 Cabeça Direcional

A cabeça é um quadrado preto com dois olhos claros cuja posição varia conforme a direção:

| Direção | Olhos |
|---|---|
| `RIGHT` | lado direito |
| `LEFT` | lado esquerdo |
| `UP` | lado superior |
| `DOWN` | lado inferior |

### 4.3 Pontuação

Exibida no canto superior esquerdo no formato `PTS: {valor}`.

## 5. Dependências

- `pygame` — renderização, eventos, clock.

## 6. Fluxo de Execução

```
__main__
  └─ SnakeGame()
       └─ reset()
       └─ rodar()
            ├─ [loop principal]
            │    ├─ eventos (teclado, quit)
            │    ├─ mover()  [se não game_over]
            │    ├─ desenhar()  [se não game_over]
            │    └─ tela_game_over()  [se game_over]
            └─ pygame.quit()
```
