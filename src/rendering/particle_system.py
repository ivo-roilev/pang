"""
Particle system for visual effects.

Provides particle effects for ball pops and confetti celebrations.
Particles are visual-only with no collision detection.
"""

import random
import math
from dataclasses import dataclass


@dataclass
class Particle:
    """
    A single particle with physics simulation.
    
    Particles have position, velocity, and lifetime. They are affected by gravity
    and shrink linearly to zero size over their lifetime.
    """
    
    def __init__(self, x, y, vx, vy, color, radius, lifetime, gravity):
        """
        Initialize a particle.
        
        Args:
            x: Initial X position
            y: Initial Y position
            vx: Initial X velocity (pixels/second)
            vy: Initial Y velocity (pixels/second)
            color: RGB color tuple
            radius: Initial radius in pixels
            lifetime: Particle lifetime in seconds
            gravity: Gravity acceleration (pixels/second²)
        """
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.color = color
        self.initial_radius = radius
        self.lifetime = lifetime
        self.gravity = gravity
        self.age = 0.0
        self.alive = True
    
    def update(self, delta_time):
        """
        Update particle physics and age.
        
        Args:
            delta_time: Time elapsed since last frame (seconds)
        """
        if not self.alive:
            return
        
        # Update age
        self.age += delta_time
        
        # Check if particle should die
        if self.age >= self.lifetime:
            self.alive = False
            return
        
        # Update position
        self.x += self.vx * delta_time
        self.y += self.vy * delta_time
        
        # Apply gravity
        self.vy += self.gravity * delta_time
    
    def get_current_radius(self):
        """
        Get current particle radius (shrinks linearly to 0).
        
        Returns:
            float: Current radius in pixels
        """
        if not self.alive:
            return 0.0
        
        # Linear shrink from initial_radius to 0 over lifetime
        life_factor = 1.0 - (self.age / self.lifetime)
        return self.initial_radius * life_factor
    
    def render(self, renderer):
        """
        Render the particle.
        
        Args:
            renderer: Renderer instance to draw with
        """
        if not self.alive:
            return
        
        radius = self.get_current_radius()
        if radius > 0:
            renderer.draw_circle(self.x, self.y, radius, self.color)


class ParticleSystem:
    """
    Manages a collection of particles for visual effects.
    
    Provides methods for spawning particle bursts and confetti effects.
    Enforces maximum particle count to maintain performance.
    """
    
    def __init__(self, max_particles=200):
        """
        Initialize particle system.
        
        Args:
            max_particles: Maximum number of particles allowed
        """
        self.particles = []
        self.max_particles = max_particles
    
    def update(self, delta_time):
        """
        Update all particles and remove dead ones.
        
        Args:
            delta_time: Time elapsed since last frame (seconds)
        """
        # Update all particles
        for particle in self.particles:
            particle.update(delta_time)
        
        # Remove dead particles
        self.particles = [p for p in self.particles if p.alive]
    
    def render(self, renderer):
        """
        Render all particles.
        
        Args:
            renderer: Renderer instance to draw with
        """
        for particle in self.particles:
            particle.render(renderer)
    
    def spawn_burst(self, x, y, color, count, speed_min, speed_max, lifetime, radius, gravity):
        """
        Spawn a burst of particles in all directions.
        
        Args:
            x: Burst center X position
            y: Burst center Y position
            color: Particle color (RGB tuple)
            count: Number of particles to spawn
            speed_min: Minimum particle speed (pixels/second)
            speed_max: Maximum particle speed (pixels/second)
            lifetime: Particle lifetime in seconds
            radius: Particle radius in pixels
            gravity: Gravity acceleration (pixels/second²)
        """
        # Enforce particle cap
        if len(self.particles) >= self.max_particles:
            # Remove oldest particles to make room
            excess = len(self.particles) + count - self.max_particles
            if excess > 0:
                self.particles = self.particles[excess:]
        
        # Spawn particles
        for _ in range(count):
            # Random angle for direction
            angle = random.uniform(0, 2 * math.pi)
            # Random speed within range
            speed = random.uniform(speed_min, speed_max)
            
            # Calculate velocity components
            vx = speed * math.cos(angle)
            vy = speed * math.sin(angle)
            
            # Create particle
            particle = Particle(x, y, vx, vy, color, radius, lifetime, gravity)
            self.particles.append(particle)
    
    def spawn_confetti(self, field_left, field_right, ceiling_y, count, colors, speed_min, speed_max, wobble, lifetime, radius, gravity):
        """
        Spawn confetti particles across the top of the screen.
        
        Args:
            field_left: Left boundary of play field
            field_right: Right boundary of play field
            ceiling_y: Y coordinate of ceiling (top of play area)
            count: Number of particles to spawn
            colors: List of RGB color tuples to choose from
            speed_min: Minimum downward speed (pixels/second)
            speed_max: Maximum downward speed (pixels/second)
            wobble: Maximum horizontal wobble speed (pixels/second)
            lifetime: Particle lifetime in seconds
            radius: Particle radius in pixels
            gravity: Gravity acceleration (pixels/second²)
        """
        # Enforce particle cap
        if len(self.particles) >= self.max_particles:
            # Remove oldest particles to make room
            excess = len(self.particles) + count - self.max_particles
            if excess > 0:
                self.particles = self.particles[excess:]
        
        # Spawn particles
        for _ in range(count):
            # Random position across the top
            x = random.uniform(field_left, field_right)
            y = ceiling_y
            
            # Downward velocity with random speed
            vy = -random.uniform(speed_min, speed_max)  # Negative because Y increases downward
            
            # Slight horizontal wobble
            vx = random.uniform(-wobble, wobble)
            
            # Random color from list
            color = random.choice(colors)
            
            # Create particle
            particle = Particle(x, y, vx, vy, color, radius, lifetime, gravity)
            self.particles.append(particle)
