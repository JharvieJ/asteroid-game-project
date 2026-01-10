import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)  

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):        
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:            
            return
        
        log_event("asteroid_split") 
               
        newangle = random.uniform(20, 50)

        #new asteroids rotation
        newvelocity1 = self.velocity.rotate(newangle)
        newvelocity2 = self.velocity.rotate(-newangle)
        
        #Computing the new radius for the asteroids
        splitasteroidradius = self.radius - ASTEROID_MIN_RADIUS

        #Creating New Asteroid Objects at the current asteroid position with the new radius
        splittedasteroid1 = Asteroid(self.position.x, self.position.y, splitasteroidradius)
        splittedasteroid2 = Asteroid(self.position.x, self.position.y, splitasteroidradius)

        #Split Asteroids New Velocity
        splittedasteroid1.velocity = newvelocity1 * 1.2
        splittedasteroid2.velocity = newvelocity2 * 1.2
