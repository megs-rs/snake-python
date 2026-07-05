# Snake Nokia 🐍

Recriação do clássico Snake em Python com Pygame, inspirada no visual do Nokia 3310.

## Requisitos

- Python 3
- Pygame

```bash
pip install pygame
```

## Como jogar

```bash
python3 snake_nokia_pygame.py
```

### Controles

| Tecla | Ação |
|---|---|
| Setas direcionais | Movimentar a cobra |
| R | Reiniciar (após Game Over) |
| ESC | Sair |

## Regras

- A cobra move-se continuamente na direção definida pelo jogador.
- Comer a comida (**●**) aumenta a pontuação em 10 pontos e o tamanho da cobra.
- O jogo termina ao colidir com a parede ou com o próprio corpo.
- Não é permitido inverter a direção (ex.: ir para a esquerda estando à direita).

## Estrutura do projeto

```
snake-python/
└── snake_nokia_pygame.py   (código fonte único, ~210 linhas)
```

## Licença

Não especificada.
