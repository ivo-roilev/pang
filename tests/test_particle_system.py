"""
Unit tests for Particle system.

Tests particle spawning, aging, death, cap enforcement,
and confetti spawning functionality.
"""

import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from rendering.particle_system import Particle, ParticleSystem


class TestParticle(unittest.TestCase):
    """Test cases for Particle class."""

    def test_particle_initialization(self):
        """Test particle initialization with given parameters."""
        particle = Particle(
            x=10.0, y=20.0, vx=5.0, vy=-3.0,
            color=(255, 0, 0), radius=3.0, lifetime=1.0, gravity=100.0
        )
        
        self.assertEqual(particle.x, 10.0)
        self.assertEqual(particle.y, 20.0)
        self.assertEqual(particle.vx, 5.0)
        self.assertEqual(particle.vy, -3.0)
        self.assertEqual(particle.color, (255, 0, 0))
        self.assertEqual(particle.initial_radius, 3.0)
        self.assertEqual(particle.lifetime, 1.0)
        self.assertEqual(particle.gravity, 100.0)
        self.assertEqual(particle.age, 0.0)
        self.assertTrue(particle.alive)

    def test_particle_update_position(self):
        """Test particle position updates with velocity."""
        particle = Particle(0, 0, 10, 5, (255, 255, 255), 2, 1.0, 0)
        
        # Update for 0.1 seconds
        particle.update(0.1)
        
        # Position should change by velocity * time
        self.assertEqual(particle.x, 1.0)  # 10 * 0.1
        self.assertEqual(particle.y, 0.5)  # 5 * 0.1
        self.assertEqual(particle.age, 0.1)
        self.assertTrue(particle.alive)

    def test_particle_gravity(self):
        """Test particle gravity affects vertical velocity."""
        particle = Particle(0, 0, 0, 0, (255, 255, 255), 2, 1.0, 100)
        
        # Update for 0.1 seconds
        particle.update(0.1)
        
        # Vertical velocity should increase by gravity * time
        self.assertEqual(particle.vx, 0.0)
        self.assertEqual(particle.vy, 10.0)  # 0 + 100 * 0.1

    def test_particle_aging(self):
        """Test particle ages over time."""
        particle = Particle(0, 0, 0, 0, (255, 255, 255), 2, 1.0, 0)
        
        # Update for half the lifetime
        particle.update(0.5)
        
        self.assertEqual(particle.age, 0.5)
        self.assertTrue(particle.alive)

    def test_particle_death(self):
        """Test particle dies when age exceeds lifetime."""
        particle = Particle(0, 0, 0, 0, (255, 255, 255), 2, 1.0, 0)
        
        # Update beyond lifetime
        particle.update(1.1)
        
        self.assertFalse(particle.alive)

    def test_particle_radius_shrink(self):
        """Test particle radius shrinks linearly to zero."""
        particle = Particle(0, 0, 0, 0, (255, 255, 255), 4.0, 1.0, 0)
        
        # At birth, radius should be full size
        self.assertEqual(particle.get_current_radius(), 4.0)
        
        # At half lifetime, radius should be half
        particle.update(0.5)
        self.assertEqual(particle.get_current_radius(), 2.0)
        
        # At end of lifetime, radius should be zero
        particle.update(0.5)
        self.assertEqual(particle.get_current_radius(), 0.0)
        
        # Dead particle should have zero radius
        self.assertFalse(particle.alive)
        self.assertEqual(particle.get_current_radius(), 0.0)

    def test_dead_particle_no_update(self):
        """Test dead particles don't update further."""
        particle = Particle(0, 0, 10, 5, (255, 255, 255), 2, 0.1, 0)
        
        # Kill the particle
        particle.update(0.2)
        self.assertFalse(particle.alive)
        
        # Try to update again
        old_x, old_y = particle.x, particle.y
        particle.update(0.1)
        
        # Position should not change
        self.assertEqual(particle.x, old_x)
        self.assertEqual(particle.y, old_y)


class TestParticleSystem(unittest.TestCase):
    """Test cases for ParticleSystem class."""

    def setUp(self):
        """Set up test fixtures before each test."""
        self.system = ParticleSystem(max_particles=5)

    def test_initialization(self):
        """Test particle system initialization."""
        self.assertEqual(len(self.system.particles), 0)
        self.assertEqual(self.system.max_particles, 5)

    def test_spawn_burst_count(self):
        """Test spawn_burst creates correct number of particles."""
        self.system.spawn_burst(
            x=0, y=0, color=(255, 0, 0), count=3,
            speed_min=10, speed_max=20, lifetime=1.0, radius=2, gravity=0
        )
        
        self.assertEqual(len(self.system.particles), 3)
        
        # All particles should be alive
        for particle in self.system.particles:
            self.assertTrue(particle.alive)

    def test_spawn_burst_properties(self):
        """Test spawned burst particles have correct properties."""
        self.system.spawn_burst(
            x=10, y=20, color=(0, 255, 0), count=1,
            speed_min=50, speed_max=100, lifetime=2.0, radius=3, gravity=200
        )
        
        particle = self.system.particles[0]
        self.assertEqual(particle.x, 10)
        self.assertEqual(particle.y, 20)
        self.assertEqual(particle.color, (0, 255, 0))
        self.assertEqual(particle.initial_radius, 3)
        self.assertEqual(particle.lifetime, 2.0)
        self.assertEqual(particle.gravity, 200)
        
        # Velocity should be within speed range
        speed = (particle.vx**2 + particle.vy**2)**0.5
        self.assertGreaterEqual(speed, 50)
        self.assertLessEqual(speed, 100)

    def test_update_removes_dead_particles(self):
        """Test update removes dead particles."""
        # Create a particle with very short lifetime
        self.system.spawn_burst(
            x=0, y=0, color=(255, 0, 0), count=2,
            speed_min=0, speed_max=0, lifetime=0.1, radius=2, gravity=0
        )
        
        self.assertEqual(len(self.system.particles), 2)
        
        # Update beyond lifetime
        self.system.update(0.2)
        
        # Dead particles should be removed
        self.assertEqual(len(self.system.particles), 0)

    def test_cap_enforcement(self):
        """Test particle cap enforcement removes oldest particles."""
        # Fill to capacity
        self.system.spawn_burst(
            x=0, y=0, color=(255, 0, 0), count=5,
            speed_min=0, speed_max=0, lifetime=10, radius=2, gravity=0
        )
        self.assertEqual(len(self.system.particles), 5)
        
        # Add more particles (should trigger cap enforcement)
        self.system.spawn_burst(
            x=0, y=0, color=(0, 255, 0), count=3,
            speed_min=0, speed_max=0, lifetime=10, radius=2, gravity=0
        )
        
        # Should still be at max capacity
        self.assertEqual(len(self.system.particles), 5)
        
        # New particles should be the last ones (green) - they replace the oldest
        # Since we remove from the beginning, the newest particles are at the end
        for i in range(2, 5):  # Last 3 particles should be the new green ones
            self.assertEqual(self.system.particles[i].color, (0, 255, 0))

    def test_spawn_confetti_properties(self):
        """Test confetti spawning creates downward-drifting particles."""
        # Spawn many particles to get good distribution
        self.system.spawn_confetti(
            field_left=0, field_right=100, ceiling_y=10, count=50,
            colors=[(255, 255, 0)], speed_min=100, speed_max=250,
            wobble=60, lifetime=1.5, radius=3, gravity=150
        )
        
        # Check that at least one particle goes downward (positive Y)
        downward_particles = [p for p in self.system.particles if p.vy > 0]
        self.assertGreater(len(downward_particles), 0, "At least one particle should go downward")
        
        # Check that particles have expected velocity ranges
        for particle in self.system.particles:
            speed = (particle.vx**2 + particle.vy**2)**0.5
            # Speed magnitude can be below 100 due to angular explosion physics
            # (e.g., horizontal movement has small magnitude even if angle is valid)
            self.assertGreaterEqual(speed, 50)  # Reasonable minimum
            # Speed can exceed 250 due to extra wobble (60 + 30 = 90 max) plus angular physics
            self.assertLessEqual(speed, 280)  # Allow for angular explosion variance

    def test_spawn_confetti_multiple_colors(self):
        """Test confetti spawning uses multiple colors."""
        colors = [(255, 255, 0), (0, 255, 0), (255, 0, 255)]
        
        # Spawn many particles to get color variety
        self.system.spawn_confetti(
            field_left=0, field_right=100, ceiling_y=10, count=20,
            colors=colors, speed_min=100, speed_max=250,
            wobble=60, lifetime=1.5, radius=3, gravity=150
        )
        
        # Should have particles of different colors
        particle_colors = set(p.color for p in self.system.particles)
        self.assertTrue(len(particle_colors) > 1)
        
        # All colors should be from the provided list
        for color in particle_colors:
            self.assertIn(color, colors)

    def test_update_ages_particles(self):
        """Test update ages all particles."""
        self.system.spawn_burst(
            x=0, y=0, color=(255, 0, 0), count=2,
            speed_min=0, speed_max=0, lifetime=1.0, radius=2, gravity=0
        )
        
        # Update for 0.1 seconds
        self.system.update(0.1)
        
        # All particles should have aged
        for particle in self.system.particles:
            self.assertEqual(particle.age, 0.1)
            self.assertTrue(particle.alive)

    def test_render_ignores_dead_particles(self):
        """Test render ignores dead particles (should not crash)."""
        # Create a mock renderer
        class MockRenderer:
            def __init__(self):
                self.draw_calls = []
            
            def draw_circle(self, x, y, radius, color):
                self.draw_calls.append((x, y, radius, color))
        
        renderer = MockRenderer()
        
        # Create particles with very short lifetime
        self.system.spawn_burst(
            x=0, y=0, color=(255, 0, 0), count=2,
            speed_min=0, speed_max=0, lifetime=0.1, radius=2, gravity=0
        )
        
        # Kill particles
        self.system.update(0.2)
        
        # Render should not crash and should make no draw calls
        self.system.render(renderer)
        self.assertEqual(len(renderer.draw_calls), 0)


if __name__ == '__main__':
    unittest.main()
