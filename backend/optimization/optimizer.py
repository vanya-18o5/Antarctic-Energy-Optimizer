# from dataclasses import dataclass
# from typing import Dict, List

# import pandas as pd
# import pulp


# @dataclass
# class EnergyConfig:

#     battery_capacity_kwh: float = 600.0

#     battery_initial_soc: float = 0.70

#     battery_min_soc: float = 0.20

#     battery_max_soc: float = 0.95

#     battery_max_charge_kw: float = 150.0

#     battery_max_discharge_kw: float = 150.0

#     battery_efficiency: float = 0.95

#     diesel_max_kw: float = 450.0

#     diesel_liters_per_kwh: float = 0.27


# def optimize_dispatch(
#     data: pd.DataFrame,
#     config: EnergyConfig | None = None,
# ) -> List[Dict]:

#     if config is None:
#         config = EnergyConfig()

#     # Convert battery SOC into stored kWh

#     soc_kwh = (
#         config.battery_capacity_kwh
#         * config.battery_initial_soc
#     )

#     min_soc_kwh = (
#         config.battery_capacity_kwh
#         * config.battery_min_soc
#     )

#     max_soc_kwh = (
#         config.battery_capacity_kwh
#         * config.battery_max_soc
#     )

#     results = []

#     # --------------------------------------------------
#     # OPTIMIZE EACH HOUR
#     # --------------------------------------------------

#     for _, row in data.iterrows():

#         demand = float(
#             row["demand_kw"]
#         )

#         solar_available = float(
#             row["solar_available_kw"]
#         )

#         wind_available = float(
#             row["wind_available_kw"]
#         )

#         model = pulp.LpProblem(
#             "hourly_energy_dispatch",
#             pulp.LpMinimize,
#         )

#         # --------------------------------------------------
#         # DECISION VARIABLES
#         # --------------------------------------------------

#         solar = pulp.LpVariable(
#             "solar",
#             lowBound=0,
#             upBound=solar_available,
#         )

#         wind = pulp.LpVariable(
#             "wind",
#             lowBound=0,
#             upBound=wind_available,
#         )

#         max_discharge = min(
#             config.battery_max_discharge_kw,
#             max(
#                 0,
#                 soc_kwh - min_soc_kwh,
#             ),
#         )

#         battery_discharge = pulp.LpVariable(
#             "battery_discharge",
#             lowBound=0,
#             upBound=max_discharge,
#         )

#         max_charge = min(
#             config.battery_max_charge_kw,
#             max(
#                 0,
#                 (max_soc_kwh - soc_kwh)
#                 / config.battery_efficiency,
#             ),
#         )

#         battery_charge = pulp.LpVariable(
#             "battery_charge",
#             lowBound=0,
#             upBound=max_charge,
#         )

#         diesel = pulp.LpVariable(
#             "diesel",
#             lowBound=0,
#             upBound=config.diesel_max_kw,
#         )

#         unmet = pulp.LpVariable(
#             "unmet",
#             lowBound=0,
#         )

#         # --------------------------------------------------
#         # ENERGY BALANCE
#         # --------------------------------------------------

#         model += (

#             solar

#             + wind

#             + battery_discharge

#             + diesel

#             + unmet

#             ==

#             demand

#             + battery_charge
#         )

#         # --------------------------------------------------
#         # OBJECTIVE
#         #
#         # First avoid unmet demand.
#         # Then minimize diesel.
#         # Then prefer renewables.
#         # --------------------------------------------------

#         renewable_curtailment = (

#             solar_available
#             - solar

#             + wind_available
#             - wind
#         )

#         model += (

#             100000 * unmet

#             + 1000 * diesel

#             + renewable_curtailment

#             + 0.1 * battery_discharge
#         )

#         # --------------------------------------------------
#         # SOLVE
#         # --------------------------------------------------

#         status = model.solve(
#             pulp.PULP_CBC_CMD(
#                 msg=False
#             )
#         )

#         if pulp.LpStatus[status] != "Optimal":

#             raise RuntimeError(
#                 f"Optimization failed at hour "
#                 f"{int(row['hour'])}"
#             )

#         # --------------------------------------------------
#         # RESULTS
#         # --------------------------------------------------

#         solar_value = float(
#             pulp.value(solar)
#         )

#         wind_value = float(
#             pulp.value(wind)
#         )

#         discharge_value = float(
#             pulp.value(battery_discharge)
#         )

#         charge_value = float(
#             pulp.value(battery_charge)
#         )

#         diesel_value = float(
#             pulp.value(diesel)
#         )

#         unmet_value = float(
#             pulp.value(unmet)
#         )

#         # --------------------------------------------------
#         # UPDATE BATTERY
#         # --------------------------------------------------

#         soc_kwh -= (
#             discharge_value
#             / config.battery_efficiency
#         )

#         soc_kwh += (
#             charge_value
#             * config.battery_efficiency
#         )

#         soc_kwh = max(
#             min_soc_kwh,
#             min(
#                 max_soc_kwh,
#                 soc_kwh,
#             ),
#         )

#         battery_dispatch = (
#             discharge_value
#             - charge_value
#         )

#         diesel_liters = (
#             diesel_value
#             * config.diesel_liters_per_kwh
#         )

#         renewable_used = (
#             solar_value
#             + wind_value
#         )

#         supplied_demand = max(
#             demand - unmet_value,
#             0.0001,
#         )

#         renewable_percentage = min(

#             100,

#             (
#                 renewable_used
#                 / supplied_demand
#             )
#             * 100,
#         )

#         results.append(
#             {
#                 "hour":
#                     int(row["hour"]),

#                 "demand_kw":
#                     round(demand, 2),

#                 "solar_dispatch_kw":
#                     round(solar_value, 2),

#                 "wind_dispatch_kw":
#                     round(wind_value, 2),

#                 "battery_dispatch_kw":
#                     round(
#                         battery_dispatch,
#                         2,
#                     ),

#                 "diesel_dispatch_kw":
#                     round(
#                         diesel_value,
#                         2,
#                     ),

#                 "battery_soc_pct":
#                     round(
#                         (
#                             soc_kwh
#                             / config.battery_capacity_kwh
#                         )
#                         * 100,
#                         2,
#                     ),

#                 "diesel_fuel_liters":
#                     round(
#                         diesel_liters,
#                         2,
#                     ),

#                 "renewable_pct":
#                     round(
#                         renewable_percentage,
#                         2,
#                     ),

#                 "unmet_demand_kw":
#                     round(
#                         unmet_value,
#                         2,
#                     ),
#             }
#         )
#     if __name__ == "__main__":
#      from backend.simulation.simulator import generate_station_data

#      # Generate one day of synthetic Antarctic station data
#      data = generate_station_data(seed=42)

#      # Create the optimizer
#      config = EnergyConfig()
#      result = optimize_dispatch(data, config)

#     print("\n=== RENEWABLE ENERGY OPTIMIZATION TEST ===")
#     print(f"Optimization status: {result['status']}")
#     print(f"Total demand: {result['total_demand_kwh']:.2f} kWh")
#     print(f"Solar used: {result['solar_used_kwh']:.2f} kWh")
#     print(f"Wind used: {result['wind_used_kwh']:.2f} kWh")
#     print(f"Diesel used: {result['diesel_liters']:.2f} liters")
#     print(f"Renewable share: {result['renewable_share_percent']:.2f}%")
#     print(f"Unmet demand: {result['unmet_demand_kwh']:.2f} kWh")
#     return results

#     if __name__ == "__main__":
#     from backend.simulation.simulator import generate_station_data

#     # Generate one day of synthetic Antarctic station data
#     data = generate_station_data(seed=42)

#     # Create the optimizer
#     config = EnergyConfig()
#     result = optimize_dispatch(data, config)

#     print("\n=== RENEWABLE ENERGY OPTIMIZATION TEST ===")
#     print(f"Optimization status: {result['status']}")
#     print(f"Total demand: {result['total_demand_kwh']:.2f} kWh")
#     print(f"Solar used: {result['solar_used_kwh']:.2f} kWh")
#     print(f"Wind used: {result['wind_used_kwh']:.2f} kWh")
#     print(f"Diesel used: {result['diesel_liters']:.2f} liters")
#     print(f"Renewable share: {result['renewable_share_percent']:.2f}%")
#     print(f"Unmet demand: {result['unmet_demand_kwh']:.2f} kWh")


from dataclasses import dataclass
from typing import Dict, List

import pandas as pd
import pulp


@dataclass
class EnergyConfig:
    battery_capacity_kwh: float = 600.0
    battery_initial_soc: float = 0.70
    battery_min_soc: float = 0.20
    battery_max_soc: float = 0.95
    battery_max_charge_kw: float = 150.0
    battery_max_discharge_kw: float = 150.0
    battery_efficiency: float = 0.95
    diesel_max_kw: float = 450.0
    diesel_liters_per_kwh: float = 0.27


def optimize_dispatch(
    data: pd.DataFrame,
    config: EnergyConfig | None = None,
) -> List[Dict]:

    if config is None:
        config = EnergyConfig()

    # Convert battery SOC into stored kWh
    soc_kwh = (
        config.battery_capacity_kwh
        * config.battery_initial_soc
    )

    min_soc_kwh = (
        config.battery_capacity_kwh
        * config.battery_min_soc
    )

    max_soc_kwh = (
        config.battery_capacity_kwh
        * config.battery_max_soc
    )

    results = []

    # --------------------------------------------------
    # OPTIMIZE EACH HOUR
    # --------------------------------------------------

    for _, row in data.iterrows():

        demand = float(row["demand_kw"])

        solar_available = float(
            row["solar_available_kw"]
        )

        wind_available = float(
            row["wind_available_kw"]
        )

        model = pulp.LpProblem(
            "hourly_energy_dispatch",
            pulp.LpMinimize,
        )

        # --------------------------------------------------
        # DECISION VARIABLES
        # --------------------------------------------------

        solar = pulp.LpVariable(
            "solar",
            lowBound=0,
            upBound=solar_available,
        )

        wind = pulp.LpVariable(
            "wind",
            lowBound=0,
            upBound=wind_available,
        )

        max_discharge = min(
            config.battery_max_discharge_kw,
            max(
                0,
                soc_kwh - min_soc_kwh,
            ),
        )

        battery_discharge = pulp.LpVariable(
            "battery_discharge",
            lowBound=0,
            upBound=max_discharge,
        )

        max_charge = min(
            config.battery_max_charge_kw,
            max(
                0,
                (max_soc_kwh - soc_kwh)
                / config.battery_efficiency,
            ),
        )

        battery_charge = pulp.LpVariable(
            "battery_charge",
            lowBound=0,
            upBound=max_charge,
        )

        diesel = pulp.LpVariable(
            "diesel",
            lowBound=0,
            upBound=config.diesel_max_kw,
        )

        unmet = pulp.LpVariable(
            "unmet",
            lowBound=0,
        )

        # --------------------------------------------------
        # ENERGY BALANCE
        # --------------------------------------------------

        model += (
            solar
            + wind
            + battery_discharge
            + diesel
            + unmet
            ==
            demand
            + battery_charge
        )

        # --------------------------------------------------
        # OBJECTIVE
        #
        # First avoid unmet demand.
        # Then minimize diesel.
        # Then prefer renewable energy.
        # --------------------------------------------------

        renewable_curtailment = (
            solar_available
            - solar
            + wind_available
            - wind
        )

        model += (
            100000 * unmet
            + 1000 * diesel
            + renewable_curtailment
            + 0.1 * battery_discharge
        )

        # --------------------------------------------------
        # SOLVE
        # --------------------------------------------------

        status = model.solve(
            pulp.PULP_CBC_CMD(msg=False)
        )

        if pulp.LpStatus[status] != "Optimal":
            raise RuntimeError(
                f"Optimization failed at hour "
                f"{int(row['hour'])}"
            )

        # --------------------------------------------------
        # RESULTS
        # --------------------------------------------------

        solar_value = float(
            pulp.value(solar)
        )

        wind_value = float(
            pulp.value(wind)
        )

        discharge_value = float(
            pulp.value(battery_discharge)
        )

        charge_value = float(
            pulp.value(battery_charge)
        )

        diesel_value = float(
            pulp.value(diesel)
        )

        unmet_value = float(
            pulp.value(unmet)
        )

        # --------------------------------------------------
        # UPDATE BATTERY
        # --------------------------------------------------

        soc_kwh -= (
            discharge_value
            / config.battery_efficiency
        )

        soc_kwh += (
            charge_value
            * config.battery_efficiency
        )

        soc_kwh = max(
            min_soc_kwh,
            min(
                max_soc_kwh,
                soc_kwh,
            ),
        )

        battery_dispatch = (
            discharge_value
            - charge_value
        )

        diesel_liters = (
            diesel_value
            * config.diesel_liters_per_kwh
        )

        renewable_used = (
            solar_value
            + wind_value
        )

        supplied_demand = max(
            demand - unmet_value,
            0.0001,
        )

        renewable_percentage = min(
            100,
            (
                renewable_used
                / supplied_demand
            )
            * 100,
        )

        # --------------------------------------------------
        # STORE HOURLY RESULT
        # --------------------------------------------------

        results.append(
            {
                "hour": int(row["hour"]),

                "demand_kw": round(
                    demand,
                    2,
                ),

                "solar_dispatch_kw": round(
                    solar_value,
                    2,
                ),

                "wind_dispatch_kw": round(
                    wind_value,
                    2,
                ),

                "battery_dispatch_kw": round(
                    battery_dispatch,
                    2,
                ),

                "diesel_dispatch_kw": round(
                    diesel_value,
                    2,
                ),

                "battery_soc_pct": round(
                    (
                        soc_kwh
                        / config.battery_capacity_kwh
                    )
                    * 100,
                    2,
                ),

                "diesel_fuel_liters": round(
                    diesel_liters,
                    2,
                ),

                "renewable_pct": round(
                    renewable_percentage,
                    2,
                ),

                "unmet_demand_kw": round(
                    unmet_value,
                    2,
                ),
            }
        )

    return results


# ======================================================
# TEST THE OPTIMIZER
# ======================================================

if __name__ == "__main__":

    from backend.simulation.simulator import (
        generate_station_data
    )

    # Generate one day of synthetic Antarctic
    # station data
    data = generate_station_data(seed=42)

    # Create the optimizer configuration
    config = EnergyConfig()

    # Run optimization
    results = optimize_dispatch(
        data,
        config,
    )

    # --------------------------------------------------
    # CALCULATE SUMMARY
    # --------------------------------------------------

    total_demand = sum(
        row["demand_kw"]
        for row in results
    )

    solar_used = sum(
        row["solar_dispatch_kw"]
        for row in results
    )

    wind_used = sum(
        row["wind_dispatch_kw"]
        for row in results
    )

    diesel_used = sum(
        row["diesel_fuel_liters"]
        for row in results
    )

    unmet_demand = sum(
        row["unmet_demand_kw"]
        for row in results
    )

    renewable_energy = (
        solar_used
        + wind_used
    )

    renewable_share = (
        renewable_energy
        / max(total_demand, 0.0001)
    ) * 100

    # --------------------------------------------------
    # PRINT RESULTS
    # --------------------------------------------------

    print(
        "\n=== RENEWABLE ENERGY OPTIMIZATION TEST ==="
    )

    print(
        f"Hours optimized: {len(results)}"
    )

    print(
        f"Total demand: "
        f"{total_demand:.2f} kWh"
    )

    print(
        f"Solar used: "
        f"{solar_used:.2f} kWh"
    )

    print(
        f"Wind used: "
        f"{wind_used:.2f} kWh"
    )

    print(
        f"Diesel used: "
        f"{diesel_used:.2f} liters"
    )

    print(
        f"Renewable share: "
        f"{renewable_share:.2f}%"
    )

    print(
        f"Unmet demand: "
        f"{unmet_demand:.2f} kWh"
    )