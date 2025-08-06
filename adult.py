import pygame
import sys
import time

pygame.init()

# Bengali font support
bengali_font_path = "C:/Users/Foysal/Desktop/practice code/static/NotoSansBengali_SemiCondensed-Thin.ttf"
font = pygame.font.Font(bengali_font_path, 32)
large_font = pygame.font.Font(bengali_font_path, 48)

# Screen setup
WIDTH, HEIGHT = 700, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Category-based Quiz Game with Timer")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 200, 0)
GRAY = (200, 200, 200)
BLUE = (0, 0, 255)

clock = pygame.time.Clock()
FPS = 30

# Question list (single category)
questions = [
    {"question": "যৌন স্বাস্থ্য সম্পর্কে সচেতনতা কেন জরুরি?", "options": ["স্বাস্থ্য রক্ষা", "ভুল ধারণা দূর করা", "সম্পর্ক উন্নত করা", "উপরের সব"], "answer": 3},
    {"question": "গর্ভনিরোধক পিল ব্যবহারের সঠিক সময় কখন?", "options": ["মাসিকের প্রথম দিন", "মাসিকের শেষ দিন", "যেকোনো সময়", "ডাক্তারের পরামর্শ অনুযায়ী"], "answer": 3},
    {"question": "যৌন সম্পর্কের সময় সুরক্ষা নেওয়া কেন জরুরি?", "options": ["গর্ভধারণ রোধ", "STD থেকে সুরক্ষা", "আর্থিক নিরাপত্তা", "উপরের সব"], "answer": 3},
    {"question": "Foreplay এর গুরুত্ব কী?", "options": ["শারীরিক প্রস্তুতি", "মানসিক সংযোগ", "উত্তেজনা বৃদ্ধি", "উপরের সব"], "answer": 3},
    {"question": "সম্মতি ছাড়া যৌন সম্পর্ক করা কি গ্রহণযোগ্য?", "options": ["হ্যাঁ", "না", "কখনো কখনো", "কেবল বন্ধুর সঙ্গে"], "answer": 1},
    # ... (rest of your questions)
]

# Since only one category, define category as single element list
categories = ["General"]
category_index = 0

# current_questions is just questions list itself
current_questions = questions
question_index = 0
score = 0

TIME_LIMIT = 15  # seconds per question
start_time = time.time()

selected_option = None
show_feedback = False
feedback_time = 0

def draw_text(text, font, color, x, y):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

def draw_button(text, rect, color, text_color=BLACK):
    pygame.draw.rect(screen, color, rect)
    draw_text(text, font, text_color, rect[0] + 10, rect[1] + 10)

def reset_timer():
    global start_time
    start_time = time.time()

def next_question():
    global question_index, selected_option, show_feedback, feedback_time
    question_index += 1
    selected_option = None
    show_feedback = False
    reset_timer()

def next_category():
    global category_index, question_index, current_questions, score
    # Since only one category, just reset question index and score
    question_index = 0
    score = 0
    reset_timer()

running = True
while running:
    clock.tick(FPS)
    screen.fill(WHITE)

    elapsed = time.time() - start_time
    remaining_time = max(0, TIME_LIMIT - int(elapsed))

    if question_index >= len(current_questions):
        # Show finished screen
        draw_text(f"Category '{categories[category_index]}' completed!", large_font, BLUE, 100, 50)
        draw_text(f"Score: {score}", large_font, BLACK, 100, 120)
        next_cat_btn = pygame.Rect(250, 200, 200, 50)
        draw_button("Restart Quiz", next_cat_btn, GREEN, WHITE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if next_cat_btn.collidepoint(event.pos):
                    next_category()

        pygame.display.update()
        continue

    question_data = current_questions[question_index]
    draw_text(f"Category: {categories[category_index]}", font, BLACK, 10, 10)
    draw_text(f"Score: {score}", font, BLACK, WIDTH - 120, 10)

    draw_text(f"Time Left: {remaining_time}s", font, RED if remaining_time <= 5 else BLACK, WIDTH//2 - 60, 10)

    draw_text(f"Q{question_index+1}: {question_data['question']}", font, BLACK, 50, 60)

    option_rects = []
    for i, option in enumerate(question_data['options']):
        rect = pygame.Rect(50, 120 + i*50, 600, 40)
        option_rects.append(rect)
        color = GRAY
        if selected_option == i:
            color = GREEN if i == question_data['answer'] else RED
        pygame.draw.rect(screen, color, rect)
        draw_text(option, font, BLACK, rect.x + 10, rect.y + 10)

    if show_feedback:
        if selected_option == question_data['answer']:
            draw_text("সঠিক!", large_font, GREEN, WIDTH//2 - 60, HEIGHT - 100)
        else:
            draw_text("ভুল!", large_font, RED, WIDTH//2 - 50, HEIGHT - 100)

        if time.time() - feedback_time > 2:
            show_feedback = False
            next_question()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN and not show_feedback:
            pos = event.pos
            for i, rect in enumerate(option_rects):
                if rect.collidepoint(pos):
                    selected_option = i
                    if selected_option == question_data['answer']:
                        score += 1
                    show_feedback = True
                    feedback_time = time.time()

    # Auto move to next question if time runs out
    if remaining_time <= 0 and not show_feedback:
        selected_option = None
        show_feedback = True
        feedback_time = time.time()

    pygame.display.update()

pygame.quit()
sys.exit()
