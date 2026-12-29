"""Functions implementing the Currency Exchange exercise."""


def exchange_money(budget, exchange_rate):
    """Estimate value after exchange.

    :param budget: float - amount of money you are planning to exchange.
    :param exchange_rate: float - unit value of the foreign currency.
    :return: float - exchanged value of the foreign currency you can receive.
    """
    return budget / exchange_rate


def get_change(budget, exchanging_value):
    """Calculate currency left after an exchange.

    :param budget: float - amount of money before exchange.
    :param exchanging_value: float - amount that is taken from the budget to be exchanged.
    :return: float - amount of money left from the budget.
    """
    return budget - exchanging_value


def get_value_of_bills(denomination, number_of_bills):
    """Calculate value of bills.

    :param denomination: int - the value of a single bill.
    :param number_of_bills: int - total number of bills.
    :return: int - total value of the bills (excluding fractional amounts).
    """
    return denomination * number_of_bills


def get_number_of_bills(amount, denomination):
    """Calculate number of bills.

    :param amount: float - the starting amount.
    :param denomination: int - the value of a single bill.
    :return: int - number of whole bills that fit into the amount.
    """
    return amount // denomination


def get_leftover_of_bills(amount, denomination):
    """Calculate leftover after exchanging into bills.

    :param amount: float - the starting amount.
    :param denomination: int - the value of a single bill.
    :return: float - the leftover amount that cannot be returned as a bill.
    """
    return amount % denomination


def exchangeable_value(budget, exchange_rate, spread, denomination):
    """Calculate value after exchange.

    :param budget: float - the amount of your money you are planning to exchange.
    :param exchange_rate: float - the unit value of the foreign currency.
    :param spread: int - percentage that is taken as an exchange fee.
    :param denomination: int - the value of a single bill.
    :return: int - maximum value you can get of the new currency.
    """
    actual_rate = exchange_rate * (1 + spread / 100)
    exchanged = budget / actual_rate
    return int((exchanged // denomination) * denomination)