import pygame
from pygame.locals import *
pygame.init()
width=1200
height=600
screen=pygame.display.set_mode((width,height))
pygame.display.set_caption("SPACE INVADERS GAME")
bg=pygame.image.load("l7-spaceinvaders/spacebg.png")
shipone=pygame.image.load("l7-spaceinvaders/redship.png")
shiptwo=pygame.image.load("l7-spaceinvaders/yellowship.png")

redship=pygame.transform.rotate(pygame.transform.scale(shipone,(60,40)),90)
yellowship=pygame.transform.rotate(pygame.transform.scale(shiptwo,(60,40)),270)

def drawwindow(red,yellow):
    screen.blit(bg,(0,0))
    screen.blit(redship,(red.x,red.y))
    screen.blit(yellowship,(yellow.x,yellow.y))
    pygame.display.update()

def main():
  red=pygame.Rect(250,250,60,40)
  yellow=pygame.Rect(750,250,60,40)
  while True:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
          exit()
    drawwindow(red,yellow)
    pygame.display.update()

main()