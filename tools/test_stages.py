"""Proves every stage can be finished: a bot searches for a full run without losing
a life, then the same button presses are replayed through the real game.

Run: python tools/test_stages.py [folder for screenshots]
"""
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "library", "user", "games", "ClimbThePlanet", "game"))

import stage as st
from game import Game
from sounds import RANK, TUNES

# places the bot must reach on each stage, in order: (x, y, keys held by then)
ROUTES = [
    [(430, 470, 0), (430, 414, 0), (345, 414, 0), (130, 414, 0), (20, 414, 1), (110, 414, 1), (110, 358, 1),
     (255, 358, 1), (450, 358, 1), (450, 302, 1), (300, 302, 1), (165, 302, 1), (20, 302, 2), (240, 302, 2),
     (240, 246, 2), (118, 246, 2), (20, 246, 3), (185, 246, 3), (300, 246, 3), (430, 246, 3), (455, 246, 3),
     (455, 190, 3), (30, 190, 3), (30, 134, 3), (75, 134, 3), (265, 134, 3), (430, 134, 3)],
    [(340, 470, 0), (382, 451, 0), (432, 433, 0), (390, 414, 0), (262, 414, 0), (196, 414, 0), (119, 414, 0), (50, 414, 0),
     (16, 414, 1), (30, 358, 1), (140, 358, 1), (195, 358, 1), (261, 358, 1), (327, 358, 1), (385, 358, 1),
     (466, 358, 2), (410, 358, 2), (410, 302, 2), (300, 302, 2), (210, 305, 2), (120, 302, 2), (40, 302, 2),
     (40, 283, 2), (90, 265, 2), (130, 246, 2), (240, 246, 2), (294, 246, 2), (358, 246, 2), (415, 246, 2),
     (466, 246, 3), (425, 246, 3), (425, 190, 3), (350, 190, 3), (200, 190, 3), (100, 190, 3), (104, 171, 3),
     (166, 152, 3), (227, 134, 3), (285, 134, 3), (400, 134, 3), (400, 78, 3), (260, 78, 3), (213, 78, 3),
     (156, 78, 3), (100, 78, 3), (44, 78, 3)],
    [(220, 470, 0), (450, 470, 0), (450, 414, 0), (340, 414, 0), (170, 414, 0), (90, 414, 0), (16, 414, 1), (100, 414, 1),
     (100, 358, 1), (187, 358, 1), (253, 358, 1), (319, 358, 1), (375, 358, 1), (440, 358, 1), (440, 302, 1),
     (300, 302, 1), (228, 302, 1), (80, 302, 1), (16, 302, 2), (50, 283, 2), (104, 265, 2), (145, 246, 2),
     (290, 246, 2), (345, 246, 2), (396, 246, 2), (464, 246, 3), (420, 246, 3), (420, 190, 3), (265, 190, 3),
     (30, 190, 3), (30, 134, 3), (112, 134, 3), (240, 134, 3), (312, 134, 3), (363, 134, 3), (412, 134, 3),
     (455, 134, 3), (455, 78, 3), ("boss", 78, 1), ("boss", 78, 2), ("boss", 78, 3), (34, 78, 3)],
]
MOVES = [0, st.LEFT, st.RIGHT, st.UP, st.DOWN, st.A, st.A | st.LEFT, st.A | st.RIGHT]
HOLD, BEAM = 6, 70


def reached(s, goal):
    x, y, keys = goal
    if x == "boss":
        return s.hits >= keys
    return abs(s.x - x) <= 9 and abs(s.y - y) <= 7 and (s.ground or s.ladder is not None) and len(s.keys) >= keys


def search(number, loop=0):
    route = ROUTES[number]
    beam = [(st.Stage(loop, number=number), 0, None)]              # stage, next waypoint, history link
    for _ in range(st.LEVELS[number].battery // HOLD + 200):
        found = {}
        for s, at, past in beam:
            for m in MOVES:
                if m & st.A and not s.ground:
                    continue
                n, goal = s.copy(), at
                for k in range(HOLD):
                    n.step(m, m & st.A if k == 0 else 0)
                    while goal < len(route) and reached(n, route[goal]):
                        goal += 1
                    if n.state != "play":
                        break
                link = (past, m)
                if n.state == "clear":
                    out = []
                    while link:
                        out.append(link[1])
                        link = link[0]
                    return out[::-1], n
                if n.state != "play":
                    continue
                g = route[min(goal, len(route) - 1)]
                if g[0] == "boss":              # close in when his guard is down, otherwise keep back
                    gap = abs(n.x - (n.boss[0] if n.boss else 240))
                    away = gap if n.boss and n.boss_open() else abs(gap - 60)
                else:
                    away = abs(n.x - g[0])
                cost = -1000 * goal + away + 4 * abs(n.y - g[1])
                key = (goal, int(n.x) // 5, int(n.y) // 5, n.ground, n.ride)
                if key not in found or cost < found[key][0]:
                    found[key] = (cost, n, goal, link)
        if not found:
            break
        beam = [(n, g, p) for _, n, g, p in sorted(found.values(), key=lambda f: f[0])[:BEAM]]
    print("stuck near waypoint", max(b[1] for b in beam), route[max(b[1] for b in beam)])
    return None, None


def replay(number, moves, shots):
    g = Game()
    g.pick = number
    g.update(0, 0)
    if shots:
        g.screen.save_png(os.path.join(shots, "title-%d.png" % (number + 1)), 2)
    g.update(st.A, st.A)
    t, frames, seen, sounds = time.perf_counter(), 0, set(), set()
    for m in moves:
        for k in range(HOLD):
            if g.stage.state == "play":
                sounds.update(g.update(m, m & st.A if k == 0 else 0))
                frames += 1
                tag = "stage%d-%d" % (number + 1, g.stage.y // 56)
                if shots and frames % 25 == 10 and tag not in seen:
                    seen.add(tag)
                    g.screen.save_png(os.path.join(shots, tag + ".png"), 2)
    print("stage %d: average frame %.2f ms (33 ms available)" % (
        number + 1, (time.perf_counter() - t) * 1000 / frames))
    assert g.stage.state == "clear" and g.stage.lives == 3, "replay did not match the search"
    assert sounds <= set(TUNES) == set(RANK), "every event needs a sound"
    while g.mode != "clear":
        g.update(0, 0)
    g.update(0, 0)
    if shots:
        g.screen.save_png(os.path.join(shots, "clear-%d.png" % (number + 1)), 2)
    for _ in range(25):
        g.update(0, 0)
    sounds = g.update(st.A, st.A)
    if g.mode == "ending":
        assert sounds == ["ending"]
        for _ in range(70):
            g.update(0, 0)
        if shots:
            g.screen.save_png(os.path.join(shots, "ending.png"), 2)
        g.update(st.A, st.A)
    return g


def main():
    shots = sys.argv[1] if len(sys.argv) > 1 else None
    for number in range(len(st.LEVELS)):
        for loop in (0, 1, 3):
            moves, end = search(number, loop)
            assert moves, "no way through stage %d on loop %d" % (number + 1, loop + 1)
            assert end.got_charge, "the battery pickup is on the way and should be collected"
            print("stage %d loop %d: finished in %.0f s, no lives lost, score %d" % (
                number + 1, loop + 1, end.frame / st.FPS, end.score))
            if loop == 0:
                first = moves
        g = replay(number, first, shots)
        want = (number + 1, 0) if number + 1 < len(st.LEVELS) else (0, 1)
        assert (g.stage.number, g.stage.loop) == want, "clearing a stage should lead to the next"
    assert g.stage.shell, "the Turtle's shell should help once he has been freed"

    # the shell takes the first hit, then hazards hurt again
    s = g.stage
    while s.lives == 3 and s.frame < 60 * st.FPS:
        was = s.shell
        s.step(st.RIGHT if s.x < 200 else 0, 0)
    assert s.lives == 2 and not was, "the shell should take exactly one hit"

    # Sharky: one call per life, and he clears the catwalk ahead
    s = st.Stage(number=1)
    for _ in range(50):
        s.step(0, 0)
    s.step(st.DOWN | st.A, st.A)
    assert s.bite and not s.shark and s.ground, "down + A should call Sharky"
    for _ in range(110):
        s.step(0, 0)
    assert s.bite is None and s.broken, "Sharky should bite the surge and then leave"
    s.step(st.DOWN | st.A, st.A)
    assert not s.bite and not s.ground, "a second call is just a jump"

    # the boss: his guard hurts, Sharky bites through it, and the cage stays shut until he is beaten
    s = st.Stage(number=2)
    s.keys, s.spawn, s.shell = (0, 1, 2), (455, 78), False
    s.place()
    for _ in range(60):
        s.step(0, 0)
    assert s.boss and s.hits == 0
    s.x, s.safe = float(s.boss[0]), 0
    while not s.boss_open() and s.state == "play":
        s.step(0, 0)
    assert s.lives == 2, "his guard should hurt"
    while s.state != "play" or s.boss[1] < st.APPEAR:
        s.step(0, 0)
    s.face = -1
    s.step(st.DOWN | st.A, st.A)
    while s.bite:
        s.step(0, 0)
    assert s.hits == 1, "Sharky should bite through his guard"
    s.x, s.safe = float(s.level.cage[0]), 500
    s.step(0, 0)
    assert s.state == "play", "the cage stays shut until he is beaten"

    s = st.Stage(number=2)                          # standing under him is out of reach, both ways
    s.keys, s.spawn, s.shell = (0, 1, 2), (455, 78), False
    s.place()
    s.step(0, 0)
    for s.boss[1], floor in ((st.APPEAR, 470), (st.APPEAR + st.AIM, 470), (st.APPEAR + st.AIM, 134)):
        s.x, s.y, s.ground, s.safe = 240.0, float(floor), True, 0
        s.step(0, 0)
        assert s.hits == 0 and s.lives == 3, "the boss fight only happens on the roof"

    s.y, s.waves = 470.0, ()                        # off the roof he stops, on the roof he starts over
    for _ in range(10 * st.FPS):
        s.step(0, 0)
        assert not s.waves and "pulse" not in s.events, "no shock waves while nobody is on the roof"
    s.x, s.y, s.ground, s.safe = 455.0, 78.0, True, 999
    for _ in range(st.APPEAR + st.AIM + 2):
        s.step(0, 0)
    assert s.waves and s.boss_open(), "his attack should start over back on the roof"

    s = st.Stage()                                  # a hit on an almost empty battery costs one life, not two
    s.battery = 3 * st.FPS
    s.die()
    for _ in range(20 * st.FPS):
        s.step(0, 0)
    assert s.lives == 2 and s.state == "play", "you need a fair chance after a late hit"

    # wherever you restart, standing still is safe
    for number, level in enumerate(st.LEVELS):
        for spot in [(40, 470)] + [(x, top) for x, top, _ in level.ladders] + level.checks:
            for phase in range(0, 740, 37):
                s = st.Stage(number=number)
                s.clock, s.spawn, s.shell, s.calm = s.clock + phase, spot, False, 10 ** 9
                s.place()
                for _ in range(20 * st.FPS):
                    s.step(0, 0)
                assert s.lives == 3, "stage %d: something reaches the restart spot %s" % (number + 1, spot)

    # menus must not collect memory
    for mode in ("title", "over", "clear", "ending", "pause"):
        g.start()
        g.mode = mode
        for _ in range(100):
            g.update(0, 0)
        size = len(g.screen.drawn)
        for _ in range(100):
            g.update(0, 0)
        assert len(g.screen.drawn) <= size + 20, "the %s screen keeps collecting memory" % mode

    # losing: stand in the first surge's path until every life is gone
    g.start(number=0)
    for _ in range(40 * st.FPS):
        if g.mode == "over":
            break
        g.update(st.RIGHT if g.stage.x < 200 else 0, 0)
    assert g.mode == "over", "standing in a hazard should end the game"
    print("shell, Sharky, boss, restart spots, menus and game over work. All checks passed.")


if __name__ == "__main__":
    main()
