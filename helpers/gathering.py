from .general import log
from py_stealth import (
    GetStaticTilesArray,
    GetLandTilesArray,
    WorldNum,
    GetX,
    GetY,
    Self,
)


def find_tiles(tiles: list[int], radius: int) -> set[int, int, int, int]:
    center_x, center_y = GetX(Self()), GetY(Self())
    min_x, min_y = center_x-radius, center_y-radius
    max_x, max_y = center_x+radius, center_y+radius
    tiles_coordinates = []
    for tile in tiles:
        tiles_coordinates += GetStaticTilesArray(
            min_x, min_y, max_x, max_y, WorldNum(), [tile])
        for land_tile in GetLandTilesArray(
                min_x, min_y, max_x, max_y, WorldNum(), [tile]):
            tiles_coordinates.append([land_tile.tile,
                                      land_tile.x, land_tile.y, land_tile.z])
    log(f"Found {str(len(tiles_coordinates))} tiles")
    log(f"Tiles: {tiles_coordinates}")
    return tiles_coordinates
