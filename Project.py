import random
import mariadb

connection = mariadb.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    # password="PASSWORD",
    database="flight_game",
    autocommit=True
)


def get_airports ()



MONTHS = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"]


START_MONEY = 3000
FLIGHT_COST = 100
ENTRY_FEE = 50

START_SKILL = 20
WIN_THRESHOLD = 70 # random(1..100) + skill >= ??????

