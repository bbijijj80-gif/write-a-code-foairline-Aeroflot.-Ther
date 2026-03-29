#!/usr/bin/env python3
"""
Игра про котика в терминале
Управляйте котиком с помощью стрелок, ловите мышек и избегайте собак!
"""

import curses
import random
import time

# ASCII арт котика
CAT = [
    "  /\\_/\\  ",
    " ( o.o ) ",
    "  > ^ <  "
]

# ASCII арт мышки
MOUSE = [
    "  _   _",
    " (o)_(o)",
    "  \\_ _/"
]

# ASCII арт собаки (враг)
DOG = [
    "  / \\_/\\ ",
    " ( 0.0 ) ",
    "  >  v <  "
]

def draw_cat(stdscr, y, x):
    """Рисует котика на позиции (y, x)"""
    for i, line in enumerate(CAT):
        try:
            stdscr.addstr(y + i, x, line, curses.color_pair(1))
        except curses.error:
            pass

def draw_mouse(stdscr, y, x):
    """Рисует мышку на позиции (y, x)"""
    for i, line in enumerate(MOUSE):
        try:
            stdscr.addstr(y + i, x, line, curses.color_pair(2))
        except curses.error:
            pass

def draw_dog(stdscr, y, x):
    """Рисует собаку на позиции (y, x)"""
    for i, line in enumerate(DOG):
        try:
            stdscr.addstr(y + i, x, line, curses.color_pair(3))
        except curses.error:
            pass

def main(stdscr):
    # Настройка curses
    curses.curs_set(0)  # Скрыть курсор
    stdscr.nodelay(1)   # Неблокирующий ввод
    stdscr.timeout(100) # Таймаут для ввода (мс)
    
    # Инициализация цветов
    curses.start_color()
    curses.init_pair(1, curses.COLOR_YELLOW, curses.COLOR_BLACK)  # Котик
    curses.init_pair(2, curses.COLOR_WHITE, curses.COLOR_BLACK)   # Мышка
    curses.init_pair(3, curses.COLOR_RED, curses.COLOR_BLACK)     # Собака
    curses.init_pair(4, curses.COLOR_GREEN, curses.COLOR_BLACK)   # Текст
    
    height, width = stdscr.getmaxyx()
    
    # Позиция котика
    cat_y = height // 2
    cat_x = width // 2
    
    # Позиция мышки
    mouse_y = random.randint(0, height - 4)
    mouse_x = random.randint(0, width - 8)
    
    # Позиция собаки
    dog_y = random.randint(0, height - 4)
    dog_x = random.randint(0, width - 8)
    
    # Счет
    score = 0
    dog_speed = 0.5  # Начальная скорость собаки
    
    # Направление движения собаки
    dog_dy = random.choice([-1, 1])
    dog_dx = random.choice([-1, 1])
    
    last_dog_move = time.time()
    
    while True:
        stdscr.clear()
        
        # Отрисовка границ
        for i in range(width):
            try:
                stdscr.addch(0, i, '-')
                stdscr.addch(height - 1, i, '-')
            except curses.error:
                pass
        
        # Отрисовка счета
        score_text = f"Счет: {score} | Стрелки - движение | Q - выход"
        try:
            stdscr.addstr(0, 2, score_text, curses.color_pair(4))
        except curses.error:
            pass
        
        # Обработка ввода
        key = stdscr.getch()
        
        if key == ord('q') or key == ord('Q'):
            break
        
        # Движение котика
        if key == curses.KEY_UP and cat_y > 1:
            cat_y -= 1
        elif key == curses.KEY_DOWN and cat_y < height - 4:
            cat_y += 1
        elif key == curses.KEY_LEFT and cat_x > 0:
            cat_x -= 1
        elif key == curses.KEY_RIGHT and cat_x < width - 9:
            cat_x += 1
        
        # Проверка столкновения с мышкой
        if abs(cat_y - mouse_y) < 3 and abs(cat_x - mouse_x) < 6:
            score += 1
            mouse_y = random.randint(1, height - 4)
            mouse_x = random.randint(0, width - 8)
            # Увеличиваем сложность
            if score % 3 == 0:
                dog_speed = min(dog_speed + 0.1, 2.0)
        
        # Движение собаки
        current_time = time.time()
        if current_time - last_dog_move > dog_speed:
            last_dog_move = current_time
            
            # Движение к котику
            if dog_y < cat_y:
                dog_y += 1
            elif dog_y > cat_y:
                dog_y -= 1
            
            if dog_x < cat_x:
                dog_x += 1
            elif dog_x > cat_x:
                dog_x -= 1
            
            # Ограничение границами
            dog_y = max(1, min(dog_y, height - 4))
            dog_x = max(0, min(dog_x, width - 8))
        
        # Проверка столкновения с собакой
        if abs(cat_y - dog_y) < 3 and abs(cat_x - dog_x) < 6:
            # Game Over
            stdscr.clear()
            game_over_text = [
                "GAME OVER!",
                f"Ваш счет: {score}",
                "",
                "Нажмите любую клавишу для выхода"
            ]
            
            start_y = height // 2 - 2
            for i, line in enumerate(game_over_text):
                try:
                    x_pos = (width - len(line)) // 2
                    stdscr.addstr(start_y + i, x_pos, line, curses.color_pair(3))
                except curses.error:
                    pass
            
            stdscr.refresh()
            stdscr.nodelay(0)  # Блокирующий ввод
            stdscr.getch()
            break
        
        # Отрисовка объектов
        draw_mouse(stdscr, mouse_y, mouse_x)
        draw_dog(stdscr, dog_y, dog_x)
        draw_cat(stdscr, cat_y, cat_x)
        
        stdscr.refresh()

if __name__ == "__main__":
    print("=" * 50)
    print("ДОБРО ПОЖАЛОВАТЬ В ИГРУ ПРО КОТИКА!")
    print("=" * 50)
    print("\nУправление:")
    print("  Стрелки - движение котика")
    print("  Q - выход из игры")
    print("\nЦель: Ловите мышек 🐭 и избегайте собак 🐕!")
    print("\nНажмите Enter чтобы начать...")
    input()
    
    curses.wrapper(main)
