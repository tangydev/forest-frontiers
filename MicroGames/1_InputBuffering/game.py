import pygame

TITLE = "1 - Input Buffering"
BUFFERED_FRAMES_TO_JUMP = 6
BUFFERED_FRAMES_TO_ATTACK = 12
BUFFERED_FRAMES_TO_ROLL = 12

class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 32, 32)
        self.positionY = y
        self.velocityY = 0.0
        self.walkSpeed = 300
        self.gravity = 1200
        self.jumpSpeed = 600
        self.isOnGround = False
        self.font = pygame.font.Font(None, 28)
        self.jumpBuffer = 0
        self.facing = 1
        self.attackTimer = 0
        self.attackHeld = False

    def handle_input(self, tick, solids):
        keys = pygame.key.get_pressed()

        inputX = keys[pygame.K_d] - keys[pygame.K_a]
        inputY = keys[pygame.K_w] - keys[pygame.K_s]
        attack = keys[pygame.K_j]
        jumpPressed = keys[pygame.K_SPACE]

        # Push out of any collided wall
        self.rect.x += inputX * self.walkSpeed * tick

        for solid in solids:
            if self.rect.colliderect(solid):
                if inputX > 0:
                    self.rect.right = solid.left
                elif inputX < 0:
                    self.rect.left = solid.right

        # Jumping with buffer!
        if jumpPressed and self.isOnGround:
            self.jumpBuffer += 1
        else:
            self.jumpBuffer = 0
        if self.jumpBuffer >= BUFFERED_FRAMES_TO_JUMP:
            self.jumpBuffer = 0
            self.velocityY = -self.jumpSpeed

        # Attack
        if inputX != 0:
            self.facing = inputX # Which way player is facing
        if self.attackTimer > 0:
            self.attackTimer -= 1
        if attack and not self.attackHeld and self.attackTimer == 0:
            self.attackTimer = BUFFERED_FRAMES_TO_ATTACK
        self.attackHeld = attack


    def apply_gravity(self, tick):
        self.velocityY += self.gravity * tick
        self.positionY += self.velocityY * tick
        self.rect.y = round(self.positionY)

    def check_collision(self, solids):
        for solid in solids:
            if self.rect.colliderect(solid):
                # Falling
                if self.velocityY > 0:
                    self.rect.bottom = solid.top
                # Head bonk
                elif self.velocityY < 0:
                    self.rect.top = solid.bottom

                self.positionY = float(self.rect.y)
                self.velocityY = 0.0

        probe = self.rect.move(0, 1)
        self.isOnGround = any(probe.colliderect(solid) for solid in solids)

    def draw_slash(self, surface):
        progress = (BUFFERED_FRAMES_TO_ATTACK - self.attackTimer) / (BUFFERED_FRAMES_TO_ATTACK - 1)

        # Swing
        angle = -50 + 100 * progress

        if self.facing < 0:
            angle = 180 - angle

        blade = pygame.Surface((40, 8), pygame.SRCALPHA)
        blade.fill((0, 255, 255))

        rotated = pygame.transform.rotate(blade, -angle)
        offset = pygame.math.Vector2(36, 0).rotate(angle)
        surface.blit(rotated, rotated.get_rect(center=self.rect.center + offset))

    def draw_combat_roll(self, surface, progress):
        angle = -360 * progress * self.facing

        body = pygame.Surface(self.rect.size, pygame.SRCALPHA)
        body.fill((240, 90, 90))

        pygame.draw.rect(body, (255, 255, 255), (0, 0, self.rect.width, 6))

        rotated = pygame.transform.rotate(body, angle)
        surface.blit(rotated, rotated.get_rect(center=self.rect.center))

    def update(self, tick, solids, bounds):
        self.handle_input(tick, solids)
        self.apply_gravity(tick)
        self.check_collision(solids)
        self.rect.clamp_ip(bounds)

    def draw(self, surface):
        
        pygame.draw.rect(surface, (240, 90, 90), self.rect)
        if self.attackTimer > 0:
            self.draw_slash(surface)
        text = self.font.render(f"A - Left, D - Right\nJ - Attack\nK - Roll\nSpace - Jump\nJump Buffer: {self.jumpBuffer:.0f} / {BUFFERED_FRAMES_TO_JUMP}\nAttack Buffer\nRoll Buffer", True, (255, 255, 255))
        surface.blit(text, (10, 10))

        title_text = self.font.render(TITLE, True, (255, 0, 255))
        surface.blit(title_text, (300, 10))


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("1 - Input Buffer")
        self.clock = pygame.time.Clock()
        self.player = Player(375, 275)
        self.solids = [
            pygame.Rect(50, 500, 700, 30),
            pygame.Rect(150, 400, 150, 20),
            pygame.Rect(400, 320, 150, 20),
            pygame.Rect(600, 420, 30, 80),
        ]
        self.running = True

    def run(self):
        while self.running:
            tick = self.clock.tick(60) / 1000

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            self.player.update(tick, self.solids, self.screen.get_rect())

            self.screen.fill((30, 30, 40))

            self.player.draw(self.screen)
            for solid in self.solids:
                pygame.draw.rect(self.screen, (255, 255, 255), solid)

            pygame.display.flip()

        pygame.quit()


if __name__ == "__main__":
    Game().run()