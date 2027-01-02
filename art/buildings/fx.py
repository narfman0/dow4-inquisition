"""The Inquisition's buildings in the pack (dow4-factions tools/remake/addstages_install.py): ids, stages, light and smoke. Places: metres, (x, y with the front at -y, z above the ground).

The Custodes read this file too, with their own ids and light: table("cus", ...) in their art/buildings/fx.py."""
SMOKE, STEAM = "4d2f00a6a60954548870237054c90f07", "4aef9b025c3882f49b5894ef8dc2ba56"
both = lambda x, y, z: [(x, y, z), (-x, y, z)]


def house(x, front, smoke, light, size=1.0, lamp=40000, reach=18, puff=2.0):
    """Smoke while something is made (if the faction burns anything); steam and a floodlight when the gate opens."""
    return ([{"when": "make", "effect": SMOKE, "size": size, "at": smoke}] if light[1] else []) + [
        {"when": "door", "seconds": 1.5, "effect": STEAM, "form": "light=0", "size": puff, "at": both(x, front, .3)},
        {"when": "door", "seconds": 60, "lamp": {"colour": light[0], "power": lamp, "range": reach}, "at": [(0, front - 2.2, 4.5)]}]


def table(race, light, **height):
    ID = f"bdg_{race}_"
    B = {"bld_hq": dict(ids=[ID + "hq*"], stages={"pace": [3, .5], "early": .6}, work=house(2.9, -9.4, both(2.6, 0, 22.6), light, 1.2)),
         "bld_barracks": dict(ids=[ID + "production1*"], stages={"pace": [3, .5], "early": .8}, work=house(4.9, -10.0, both(5.6, 1.5, 6.9), light, 1.0, 50000, 20)),
         "bld_machine_shrine": dict(ids=[ID + "production2*"], stages={"pace": [3, .5], "early": .9}, work=house(6.9, -11.4, [(0, -5.2, 23.2)], light, 1.5, 60000, 24, 2.6)),
         "bld_hall": dict(ids=[ID + "production3*"], stages={"pace": [3, .5], "early": .4}, work=house(4.6, -10.4, both(3.4, 1.0, 12.6), light, 1.0, 50000, 20)),
         "bld_librarium": dict(ids=[ID + "researchcenter*"], stages={"pace": [2, 2]}), "bld_teleporter": dict(ids=[ID + "redeployment*"], stages={"pace": [3, 1.5]}),
         "bld_listening_post": dict(ids=[ID + "listeningpost*"], small=True), "bld_generator": dict(ids=[ID + "powergenerator*"], stages={"pace": [2, .4]}, small=True),
         "bld_powernode": dict(ids=[ID + "powernode*"], stages={"pace": [2, .4]}, small=True), "bld_turret": dict(ids=[ID + "turretsmall*"], small=True),
         "bld_bunker": dict(ids=[ID + "turretlarge*"], small=True)}
    for m, h in height.items():
        B[m]["height"] = h
    return B


B = table("inq", ("#fff0d0", True))
