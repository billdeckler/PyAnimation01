#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Nov 27 01:58:44 2025

@author: bill
"""

import pygame
import random
import math

def randColor():
    rd = random.randint(0, 255)
    gr = random.randint(0, 255)
    bl = random.randint(0, 255)
    
    return pygame.Color(rd, gr, bl)

class Circ():
    def __init__(self):
        self.x = 960
        self.y = 540
        self.r = 2
        
        self.clr = randColor()

        self.angle = math.pi * 2 * random.random()
        self.da = self.angle / 128
        
        self.xpiv = 960
        self.ypiv = 540
        self.dist = random.randint(100, 150)
        
pts = []
n = 5

for i in range(n):
    pts.append(Circ())
    
    if i > 0:
        pts[i].xpiv = pts[i-1].x
        pts[i].ypiv = pts[i-1].y
        
    pts[i].x = pts[i].xpiv + (math.cos(pts[i].angle) * pts[i].dist * 2)
    pts[i].y = pts[i].ypiv + (math.sin(pts[i].angle) * pts[i].dist)
    
    pts[i].clr = randColor()
    if random.random() < 0.5:
        pts[i].da *= -1

elapsed = 0
        
# pygame setup
pygame.init()
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)

clock = pygame.time.Clock()
running = True

pygame.mouse.set_visible(False)

# fill the screen with a color to wipe away anything from last frame
screen.fill("black")

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_ESCAPE:
                running = False
                
            if event.key == pygame.K_SPACE:
                pts = []
                
                for i in range(n):
                    pts.append(Circ())
                    
                    if i > 0:
                        pts[i].xpiv = pts[i-1].x
                        pts[i].ypiv = pts[i-1].y
                        
                    pts[i].x = pts[i].xpiv + (math.cos(pts[i].angle) * pts[i].dist * 2)
                    pts[i].y = pts[i].ypiv + (math.sin(pts[i].angle) * pts[i].dist)
                    
                    pts[i].clr = randColor()
                    
                    if random.random() < 0.5:
                        pts[i].da *= -1

                elapsed = 0

                screen.fill("black")
                                
    elapsed += clock.get_time()
    
    if elapsed > 30000:
        pts = []
        
        for i in range(n):
            pts.append(Circ())
            
            if i > 1:
                pts[i].xpiv = pts[i-1].x
                pts[i].ypiv = pts[i-1].y
                
            pts[i].x = pts[i].xpiv + (math.cos(pts[i].angle) * pts[i].dist * 2)
            pts[i].y = pts[i].ypiv + (math.sin(pts[i].angle) * pts[i].dist)
            
            pts[i].clr = randColor()
            
            if random.random() < 0.5:
                pts[i].da *= -1

        elapsed = 0

        screen.fill("black")
                                        
    for i in range(len(pts)):
        if i > 0:
            pts[i].xpiv = pts[i-1].x
            pts[i].ypiv = pts[i-1].y
        
        pts[i].angle += pts[i].da
        
        pts[i].x = pts[i].xpiv + (math.cos(pts[i].angle) * pts[i].dist * 2)
        pts[i].y = pts[i].ypiv + (math.sin(pts[i].angle) * pts[i].dist)
        if i > 1:       
            pygame.draw.circle(screen, pts[i].clr, (pts[i].x, pts[i].y), pts[i].r)
            pygame.draw.circle(screen, pts[i].clr, (screen.get_width() - pts[i].x, pts[i].y), pts[i].r)
            pygame.draw.circle(screen, pts[i].clr, (pts[i].x, screen.get_height() - pts[i].y), pts[i].r)
            pygame.draw.circle(screen, pts[i].clr, (screen.get_width() - pts[i].x, screen.get_height() - pts[i].y), pts[i].r)
            
            pygame.draw.line(screen, pts[i].clr, (pts[i].x, pts[i].y), (pts[i].xpiv, pts[i].ypiv))
            pygame.draw.line(screen, pts[i].clr, (screen.get_width() - pts[i].x, pts[i].y), (screen.get_width() - pts[i].xpiv, pts[i].ypiv))
            pygame.draw.line(screen, pts[i].clr, (pts[i].x, screen.get_height() - pts[i].y), (pts[i].xpiv, screen.get_height() - pts[i].ypiv))
            pygame.draw.line(screen, pts[i].clr, (screen.get_width() - pts[i].x, screen.get_height() - pts[i].y), (screen.get_width() - pts[i].xpiv, screen.get_height() - pts[i].ypiv))
                                
    # flip() the display to put your work on screen
    pygame.display.flip()
            
    clock.tick(30)  # limits FPS to 60

pygame.mouse.set_visible(True)
pygame.quit()
