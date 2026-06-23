# Example file showing a basic pygame "game loop"
import pygame

# pygame setup

pygame.init()
width, height = 640, 360
screen = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()
running = True

gravity_enabled = False

box_width = 10
box_height = 10

gravity = 0.5

box_floor = height - box_height

boxes = []

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Toggle gravity on RMB press
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 3: # right mouse button
                gravity_enabled = not gravity_enabled
                print(f"C-MOON! Gravity is now {"Enabled" if gravity_enabled else "Disabled"}")

    # fill the screen with a color to wipe away anything from last frame

    # Get mouse position
    if pygame.mouse.get_pressed()[0]:
        mouse_pos = pygame.mouse.get_pos()
        boxes.append({
            "rect": pygame.Rect(mouse_pos[0] - box_width // 2, mouse_pos[1] - box_height // 2, box_width, box_height),
            "color": "black",
            "velocity": 0
        })

    # Gravity

    if gravity_enabled:
        for box in boxes:
            box["velocity"] += gravity
            if box["rect"].y + box["velocity"] < box_floor:
                box["rect"].y += box["velocity"]
            else:
                box["rect"].y = box_floor

    screen.fill("white")

    for box in boxes:
        pygame.draw.rect(screen, box["color"], box["rect"])

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()