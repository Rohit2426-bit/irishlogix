"""
Assumed parameters of the IrishLogix simulation world.

The world is semi-synthetic: quarterly levels come from official CSO statistics, while the
daily and within-day behaviour below is assumed, because daily port and customs data are not
public. Every value here is a modelling assumption, is reported in the Configuration Manual,
and the most influential ones are varied in the sensitivity analysis.
"""

PORTS = ["Dublin", "Rosslare"]
PORT_NODES = {"Dublin": "PORT_DUBLIN", "Rosslare": "PORT_ROSSLARE"}

WEEKDAY_PROFILE = [1.10, 1.10, 1.05, 1.05, 1.05, 0.85, 0.80]
HOLIDAY_FACTOR = 0.70

DISRUPTION_PROB = {"winter": 0.05, "summer": 0.015}
WARNING_HIT_RATE = 0.70
WARNING_FALSE_ALARM = 0.02

SHOCK_PERSISTENCE = 0.60
SHOCK_SD = 0.35
DISRUPTION_EFFECT = 1.20
UTILISATION_WEIGHT = 2.0

QUEUE_MEAN_HOURS = {
    "Dublin": {"Low": 0.25, "Medium": 0.60, "High": 1.40},
    "Rosslare": {"Low": 0.20, "Medium": 0.45, "High": 1.00},
}
QUEUE_SPREAD = 0.45
DISCHARGE_PEAK_EXTRA = 1.0
DISCHARGE_PEAK_DECAY_HOURS = 1.0

UNLOAD_MEDIAN_HOURS = {"Dublin": 1.0, "Rosslare": 0.8}
UNLOAD_SPREAD = 0.30

COMMODITY_MIX = {"General merchandise": 0.55, "Agrifood (SPS)": 0.30, "Machinery and parts": 0.15}
PRELODGED_PROB = 0.85
AEO_PROB = 0.30
EU_CLEARANCE_HOURS = (0.05, 0.20)
GB_BASE_MEDIAN_HOURS = 0.50
GB_BASE_SPREAD = 0.35
NOT_PRELODGED_FACTOR = 2.2
AEO_FACTOR = 0.6
NIGHT_FACTOR = 1.3
HIGH_CONGESTION_FACTOR = 1.2
PHYSICAL_CHECK_PROB = {"Agrifood (SPS)": 0.15, "General merchandise": 0.04, "Machinery and parts": 0.04}
PHYSICAL_CHECK_HOURS = (1.5, 4.0)
DOCUMENT_CHECK_PROB = 0.15
DOCUMENT_CHECK_HOURS = (0.5, 1.5)

DEPOT = "HUB_DUBLIN_M50"
FLEET_SIZE = 4
CONSIGNMENTS_PER_DAY = 5
DESTINATION_HUBS = ["HUB_DUBLIN_M50", "HUB_ATHLONE", "HUB_LIMERICK", "HUB_GALWAY",
                    "HUB_WATERFORD_INLAND", "HUB_DUNDALK", "HUB_CORK_INLAND"]
VESSEL_HOURS = (5.0, 18.0)
DELIVERY_WINDOW_HOURS = (7.0, 11.0)
LATENESS_PENALTY_EUR_PER_HOUR = 150.0

HISTORY_START = "2017-01-01"
CUSTOMS_START = "2021-01-01"
TRAIN_END = "2023-12-31"
VALID_END = "2024-12-31"
TEST_END = "2026-06-30"
