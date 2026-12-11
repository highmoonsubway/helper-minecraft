"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'X-Ray List': 'X-Ray List for Minecraft.',
    'Coordinate Book': 'Minecraft entry called Coordinate Book.',
    'Inventory Editor': 'Inventory Editor for Minecraft.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# wrre-9bbc
