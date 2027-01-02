"""What the Inquisition's buildings do (dow4-factions tools/remake/addstages.py, docs/building-doors.md). The Custodes take the same models in their own colours.

Metres of the game, the front where units walk out is -y. The gates were on the side that faced away from the exit: those buildings are turned round."""
from addstages import *

GLASS = ("violet", "glassred", "glass")
ROUND = rz(180)


def inner(S):
    S.inside("st_wall", (74, 66, 54))
    S.inside("st_floor", (60, 56, 50))


def desks(S, x, y, z=0.0, turn=18):
    for s, n in ((-1, "ba"), (1, "bb")):
        S.lampbar(T(s * S.m(x), S.m(y), S.g + S.m(z)) @ rz(s * turn), w=1.5, h=2.4, name=n)


def site(S, x, y, h):
    S.masts([(-x, -y), (x, -y), (x, y), (-x, y)], h)


def hq(S):
    """The gate with its frame and the step before it."""
    S.move(ROUND); inner(S)
    S.panes(GLASS)
    S.gate(port(4.3, 5.5, 1.3, .25), -9.2, -8.4, -5.4, 1.5, floor=.3, step=.85, seconds=.55, jamb=-5.9)
    desks(S, 4.0, -9.6)
    for s in (-1, 1):
        S.beacon((s * S.m(4.6), S.m(-7.3), S.g + S.m(1.2)), name="bc" + "lr"[s > 0])
    site(S, 10.5, 10.5, 9)
    for i, (x, y, z) in enumerate(((0, 0, 10.9), (-4.1, -5.0, 0), (4.1, -5.0, 0), (-4.1, 5.0, 0), (4.1, 5.0, 0))):     # art/hq.py of the Custodes
        S.guest(f"statue{i}", (x, y, S.g + .1 if i else z), .80 + .02 * i, .85 + .02 * i)
    S.done()


def barracks(S):
    """Hall for a walker taller than the building: the gate sinks, the roof over it opens."""
    S.move(ROUND); inner(S)
    S.panes(GLASS)
    m, g = S.m, S.g
    S.hatches(m(7.6), m(-6.6), m(3.6), g + m(5.5), g + m(9), seconds=.7)
    S.gate(port(7.6, 6.9, 0, .3), -11.5, -8.4, -6.1, 3.6, floor=.35, step=.75, seconds=.6, roof=False, top=5.5, jamb=-6.5)
    desks(S, 6.0, -12.1)
    for s in (-1, 1):
        S.beacon((s * m(5.0), m(-7.2), g + m(6.9)), r=.42, name="bc" + "lr"[s > 0])
    site(S, 13.5, 12.5, 7)
    S.done()


def shrine(S):
    """Larger than it was: the tanks come up on a lift in the open court and drive out under the tower."""
    K, m = S.K, S.m
    S.move(ROUND); inner(S)
    S.move(scale(1.45, 1.4, 1.29))
    foot = S.K.lo.z * 1.29
    c = [(a, b, F) for F, a, b in S.solids()]
    V = set()
    for a, b, F in c:                                           # the gatehouse alone is made wide enough for a tank, the tower stays round
        q = (a + b) / 2
        if b.y < m(-4.0) and abs(q.x) < m(6.6) and m(2.65) < q.z - foot < m(12.4) and b.z - foot < m(12.9):
            V |= {v for f in F for v in f.verts}
    for v in V:
        v.co.x *= 1.42
    S.move(T(0, m(1.7), m(1.95)))                                # and the court as high as the floor the tanks stand on: the piers under it show now
    S.panes(GLASS)
    S.gate(port(12.7, 9.15, 1.8, .02), -14, -14, -6.0, 1.0, floor=2.5, seconds=.8, ramp=(-7.5, -11.2), ground=False, jamb=-7.0, ribs=2)
    S.ground(m(12.6), S.g + m(2.52), m(-7.5), m(1.0), m(-11.2), "st_floor")
    desks(S, 8.6, -10.2)
    for s in (-1, 1):
        S.beacon((s * m(5.6), m(-6.6), S.g + m(10.8)), name="bc" + "lr"[s > 0])
    site(S, 13, 15, 10)
    S.done()


def hall(S):
    """The porch sinks for a Dreadnought."""
    S.move(ROUND); inner(S)
    S.move(scale(1.12, 1, 1))
    S.panes(GLASS)
    S.gate(port(7.4, 7.2, 1.4, .25), -10.3, -10.3, -5.3, 2.5, floor=.6, seconds=.65, jamb=-5.9)
    desks(S, 6.0, -10.8)
    for s in (-1, 1):
        S.beacon((s * S.m(5.4), S.m(-9.0), S.g + S.m(.75)), r=.45, name="bc" + "lr"[s > 0])
    site(S, 13, 12, 9)
    S.done()


def plain(x=0, y=0, h=0, lamps=None, **k):
    """lamps = (x, y, size): two warning lamps on the ground in front, which turn while something is studied."""
    def fn(S):
        S.panes(GLASS + ("dome",))
        for s in (-1, 1) if lamps else ():
            S.beacon((s * S.m(lamps[0]), S.m(lamps[1]), S.g + S.m(.5)), r=lamps[2], name="bc" + "lr"[s > 0])
        if x:
            site(S, x, y, h)
        S.done(**k)
    return fn


MODELS = {"bld_hq": (23.8, hq), "bld_barracks": (6.85, barracks), "bld_machine_shrine": (20.75, shrine), "bld_hall": (14.0, hall),
          "bld_librarium": (20.5, plain(7.5, 7.5, 9)), "bld_teleporter": (16.4, plain(12, 13, 8)), "bld_listening_post": (6.5, plain(lamps=(2.0, -3.4, .35))), "bld_generator": (8.35, plain(lamps=(2.2, -2.8, .35))),
          "bld_powernode": (11.55, plain(lamps=(2.4, -5.3, .4))), "bld_turret": (2.9, plain(lamps=(1.6, -2.9, .28))), "bld_bunker": (10.3, plain(lamps=(3.2, -5.4, .45)))}
