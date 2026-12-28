# ---------------------------------------------------------------------------
# Task 1: Define the expected bake time constant
# ---------------------------------------------------------------------------
EXPECTED_BAKE_TIME = 40   # Total bake time in minutes

# Each layer of lasagna takes 2 minutes to prepare
PREPARATION_TIME_PER_LAYER = 2

# ---------------------------------------------------------------------------
# Task 2: Calculate the remaining bake time
# ---------------------------------------------------------------------------
def bake_time_remaining(elapsed_bake_time):
    """Calculate the bake time remaining.

    :param elapsed_bake_time: int - baking time already elapsed.
    :return: int - remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """
    return EXPECTED_BAKE_TIME - elapsed_bake_time


# ---------------------------------------------------------------------------
# Task 3: Calculate the preparation time in minutes
# ---------------------------------------------------------------------------
def preparation_time_in_minutes(number_of_layers):
    """Calculate the preparation time in minutes.

    :param number_of_layers: int - the number of layers added to the lasagna.
    :return: int - total preparation time (in minutes).

    Function that takes the number of layers as an argument and returns how
    many minutes you would spend making them, assuming each layer takes
    2 minutes to prepare.
    """
    return number_of_layers * PREPARATION_TIME_PER_LAYER

# ---------------------------------------------------------------------------
# Task 4: Calculate the total elapsed time (prep + baking)
# ---------------------------------------------------------------------------
def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the total elapsed cooking time (prepping + baking) in minutes.

    :param number_of_layers: int - the number of layers added to the lasagna.
    :param elapsed_bake_time: int - time the lasagna has spent baking in the oven.
    :return: int - total time elapsed (in minutes) preparing and baking.

    This function takes two integers representing the number of layers and the
    time already spent baking, and returns the total minutes spent cooking.
    """
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time

print(bake_time_remaining(30))          # 10
print(preparation_time_in_minutes(2))   # 4
print(elapsed_time_in_minutes(3, 20))   # 26