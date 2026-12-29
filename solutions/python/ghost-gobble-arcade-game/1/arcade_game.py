
def eat_ghost(power_pellet_active, touching_ghost):
    """Return True if Pac-Man can eat a ghost.

    Pac-Man can eat a ghost only when a power pellet is active
    AND he is touching a ghost.
    """
    return power_pellet_active and touching_ghost


def score(touching_power_pellet, touching_dot):
    """Return True if Pac-Man scores.

    Pac-Man scores when touching either a power pellet OR a dot.
    """
    return touching_power_pellet or touching_dot


def lose(power_pellet_active, touching_ghost):
    """Return True if Pac-Man loses.

    Pac-Man loses when touching a ghost AND no power pellet is active.
    """
    return touching_ghost and not power_pellet_active


def win(has_eaten_all_dots, power_pellet_active, touching_ghost):
    """Return True if Pac-Man wins.

    Pac-Man wins when all dots have been eaten AND he has not lost.
    The `lose` function is reused to determine whether he has lost.
    """
    return has_eaten_all_dots and not lose(power_pellet_active, touching_ghost)
