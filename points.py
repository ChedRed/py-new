import math
import os
import sys

import wx

os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
import pygame

debug = False
edit = False
editval = ""
tempoint = (0, 0)

open_filinator = False

cursindex = 0

lockmouse = False
mousemotion = (0, 0)

offset = (int(0), int(0))
points = [(100, 100), (200, 150), (125, 200)]
selectindex = -1

history = [points[:]]
future = []

visualpoints = points[:]
for i in range(len(points)):
    visualpoints[i] = (points[i][0] - offset[0], points[i][1] - offset[1])

redcol = [(127, 0, 0), (180, 0, 0), (255, 0, 0)]
blucol = [(0, 0, 127), (0, 0, 200), (0, 0, 255)]

polycol = [(80, 80, 80), (120, 120, 120), (165, 165, 165), (200, 200, 200)]

colores = redcol

STRIP = 0
TRIS = 1
Pattern = STRIP

if len(sys.argv) > 1:
    if sys.argv[1] == "-d":
        debug = True

pygame.init()
pygame.font.init()
screen = pygame.display.set_mode((1280, 720), pygame.RESIZABLE | pygame.NOFRAME)
pygame.display.set_caption("Points")
pygame.display.set_icon(pygame.image.load("points.png"))
clock = pygame.time.Clock()
running = True

dfont = pygame.font.Font(pygame.font.match_font("roboto", bold=False, italic=False), 24)

app = wx.App(False)  # Create a wx application, no GUI frame needed


app.Destroy()

while running:
    mousepos = pygame.mouse.get_pos()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                lockmouse = True
                if (
                    mousepos[0] < 100
                    and mousepos[0] > 17
                    and mousepos[1] < 37
                    and mousepos[1] > 17
                ):
                    Pattern = not Pattern
                    if Pattern == TRIS:
                        colores = blucol
                    elif Pattern == STRIP:
                        colores = redcol
                    continue

                shortest = (0, 0)
                trigger = False
                for i in range(len(points)):
                    distancer = math.sqrt(
                        pow(visualpoints[i][0] - mousepos[0], 2)
                        + pow(visualpoints[i][1] - mousepos[1], 2)
                    )
                    if distancer < 8:
                        trigger = True
                        if i != selectindex:
                            selectindex = i
                        else:
                            selectindex = -1
                        break

                if not trigger:
                    history.append(points[:])
                    future.clear()
                    points.append((mousepos[0] - offset[0], mousepos[1] - offset[1]))

        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 2:
                lockmouse = False

        elif event.type == pygame.MOUSEMOTION:
            mousemotion = event.rel

        elif event.type == pygame.TEXTINPUT:
            if edit:
                if event.text in "0123456789,":
                    editval = editval[:cursindex] + event.text + editval[cursindex:]
                    cursindex += 1
                    if cursindex > len(editval):
                        cursindex = len(editval)

        elif event.type == pygame.KEYDOWN:
            if not edit:
                if event.key == pygame.K_z:
                    if pygame.key.get_pressed()[pygame.K_LMETA]:
                        if pygame.key.get_pressed()[pygame.K_LSHIFT]:
                            if len(future) > 0:
                                history.append(points)
                                points = future.pop()
                        else:
                            if len(history) > 0:
                                future.append(points)
                                points = history.pop()
                if event.key == pygame.K_o:
                    open_filinator = True

            if event.key == pygame.K_BACKSPACE:
                if edit:
                    editval = editval[: cursindex - 1] + editval[cursindex:]
                    cursindex -= 1
                else:
                    if selectindex != -1:
                        history.append(points[:])
                        future.clear()
                        del points[selectindex]
            elif event.key == pygame.K_m:
                if (selectindex != -1) and (not edit):
                    edit = True
                    tempoint = points[selectindex]

            elif event.key == pygame.K_ESCAPE:
                if edit:
                    edit = False
                    points[selectindex] = tempoint

            elif event.key == pygame.K_RETURN:
                if edit:
                    edit = False
                    if selectindex != -1:
                        newpoint = points[selectindex]
                        points[selectindex] = tempoint
                        history.append(points[:])
                        future.clear()
                        points[selectindex] = newpoint
                        editval = ""

            elif event.key == pygame.K_LEFT:
                if edit:
                    if cursindex > len(editval):
                        cursindex = len(editval)
                    cursindex -= 1
                    if cursindex < 0:
                        cursindex = 0

            elif event.key == pygame.K_RIGHT:
                if edit:
                    if cursindex < 0:
                        cursindex = 0
                    cursindex += 1
                    if cursindex > len(editval):
                        cursindex = len(editval)

    mbb = pygame.mouse.get_pressed()
    app.ProcessPendingEvents()
    if edit:
        try:
            tedit = editval.split(",")
            points[selectindex] = (int(tedit[0]), int(tedit[1]))
        except:
            points[selectindex] = tempoint

    if mbb[2]:
        offset = (offset[0] + mousemotion[0], offset[1] + mousemotion[1])

    visualpoints = points[:]
    for i in range(len(points)):
        visualpoints[i] = (points[i][0] + offset[0], points[i][1] + offset[1])

    screen.fill("black")

    if Pattern == STRIP:
        pygame.draw.line(screen, (255, 0, 0), (60, 27), (100, 27), 20)
    elif Pattern == TRIS:
        pygame.draw.line(screen, (0, 0, 255), (17, 27), (50, 27), 20)

    screen.blit(dfont.render("Tris | Strip", True, (255, 255, 255)), (20, 20))

    if edit:
        firstwidth = dfont.render("Edit: " + editval, True, (255, 255, 255)).get_width()
        screen.blit(
            dfont.render("Edit: " + editval, True, (255, 255, 255)),
            (
                (screen.get_width() / 2) - (firstwidth / 2),
                (screen.get_height() / 2) - 8,
            ),
        )
        realwidth = dfont.render("Edit: " + editval, True, (255, 255, 255)).get_width()
        fakewidth = dfont.render(
            "Edit: " + editval[:cursindex], True, (255, 255, 255)
        ).get_width()
        pygame.draw.line(
            screen,
            (255, 255, 255),
            (
                (screen.get_width() / 2) - (realwidth / 2) + fakewidth,
                (screen.get_height() / 2) - 10,
            ),
            (
                (screen.get_width() / 2) - (realwidth / 2) + fakewidth,
                (screen.get_height() / 2) + 10,
            ),
            1,
        )

    # Draw tris
    if Pattern == STRIP:
        if len(points) > 2:
            for i in range(len(points) - 2):
                pygame.draw.polygon(
                    screen,
                    polycol[i % len(polycol)],
                    [visualpoints[i], visualpoints[i + 1], visualpoints[i + 2]],
                )
    elif Pattern == TRIS:
        if len(points) > 2:
            for i in range(int(len(points) / 3)):
                pygame.draw.polygon(
                    screen,
                    polycol[i % len(polycol)],
                    [
                        visualpoints[i * 3],
                        visualpoints[i * 3 + 1],
                        visualpoints[i * 3 + 2],
                    ],
                )

    # Draw points
    for i in range(len(points)):
        pygame.draw.circle(
            screen,
            colores[i % len(colores)],
            visualpoints[i],
            8,
        )
        distancer = math.sqrt(
            pow(visualpoints[i][0] - mousepos[0], 2)
            + pow(visualpoints[i][1] - mousepos[1], 2)
        )
        if distancer < 8:
            pygame.draw.circle(screen, (0, 0, 0), visualpoints[i], 4)
        if i == selectindex:
            pygame.draw.circle(screen, (255, 255, 255), visualpoints[i], 4)

    # Render
    pygame.display.flip()

    clock.tick(60)
    mousemotion = (0, 0)


pygame.font.quit()
pygame.quit()
