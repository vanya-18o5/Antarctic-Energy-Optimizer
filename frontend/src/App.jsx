// import { useEffect, useState } from "react";
// import "./App.css";

// const API_URL = "http://127.0.0.1:8000";

// function App() {
//   const [decision, setDecision] = useState(null);
//   const [loading, setLoading] = useState(true);
//   const [error, setError] = useState("");

//   useEffect(() => {
//     async function loadDashboard() {
//       try {
//         const response = await fetch(`${API_URL}/api/decision`);

//         if (!response.ok) {
//           throw new Error("Failed to load optimization data");
//         }

//         const data = await response.json();
//         setDecision(data);
//       } catch (err) {
//         setError(err.message);
//       } finally {
//         setLoading(false);
//       }
//     }

//     loadDashboard();
//   }, []);

//   if (loading) {
//     return (
//       <div className="app loading-screen">
//         <div>
//           <div className="loading-title">ENERGY OPTIMIZER</div>
//           <div className="loading-text">
//             Loading forecasting and optimization data...
//           </div>
//         </div>
//       </div>
//     );
//   }

//   if (error) {
//     return (
//       <div className="app loading-screen">
//         <div className="error-box">
//           <h2>Backend connection failed</h2>
//           <p>{error}</p>
//           <p>
//             Make sure FastAPI is running at:
//             <br />
//             <strong>http://127.0.0.1:8000</strong>
//           </p>
//         </div>
//       </div>
//     );
//   }

//   const summary = decision.summary;
//   const forecast = decision.forecast || [];

//   const current = forecast[0] || {};

//   return (
//     <div className="app">
//       <header className="topbar">
//         <div>
//           <div className="brand">ANTARCTIC ENERGY OPTIMIZER</div>
//           <div className="subtitle">
//             AI-assisted renewable energy management system
//           </div>
//         </div>

//         <div className="status">
//           <span className="status-dot"></span>
//           SYSTEM ONLINE
//         </div>
//       </header>

//       <main className="dashboard">
//         <section className="hero">
//           <div>
//             <h1>Renewable Energy Control Dashboard</h1>
//             <p>
//               ML forecasting → optimization → intelligent energy dispatch
//             </p>
//           </div>

//           <div className="data-badge">
//             SYNTHETIC / DEMO DATA
//           </div>
//         </section>

//         <section className="kpi-grid">
//           <div className="card kpi">
//             <span className="label">Renewable Share</span>
//             <strong>
//               {summary.average_renewable_percentage}%
//             </strong>
//             <span className="kpi-note">Optimized forecast</span>
//           </div>

//           <div className="card kpi">
//             <span className="label">Diesel Consumption</span>
//             <strong>
//               {summary.total_diesel_liters} L
//             </strong>
//             <span className="kpi-note">24-hour forecast</span>
//           </div>

//           <div className="card kpi">
//             <span className="label">Unmet Demand</span>
//             <strong>
//               {summary.total_unmet_demand_kwh} kWh
//             </strong>
//             <span className="kpi-note">Reliability indicator</span>
//           </div>

//           <div className="card kpi">
//             <span className="label">Battery SOC</span>
//             <strong>
//               {summary.final_battery_soc_pct}%
//             </strong>
//             <span className="kpi-note">End of forecast</span>
//           </div>
//         </section>

//         <section className="grid-two">
//           <div className="card">
//             <div className="card-header">
//               <div>
//                 <h2>Current Conditions</h2>
//                 <p>Simulated operating conditions</p>
//               </div>
//               <span className="live-label">LIVE</span>
//             </div>

//             <div className="conditions">
//               <div>
//                 <span>Temperature</span>
//                 <strong>
//                   {current.temperature_c ?? "--"} °C
//                 </strong>
//               </div>

//               <div>
//                 <span>Solar Irradiance</span>
//                 <strong>
//                   {current.solar_irradiance_wm2 ?? "--"} W/m²
//                 </strong>
//               </div>

//               <div>
//                 <span>Wind Speed</span>
//                 <strong>
//                   {current.wind_speed_ms ?? "--"} m/s
//                 </strong>
//               </div>

//               <div>
//                 <span>Forecast Demand</span>
//                 <strong>
//                   {current.demand_forecast_kw ?? "--"} kW
//                 </strong>
//               </div>
//             </div>
//           </div>

//           <div className="card">
//             <div className="card-header">
//               <div>
//                 <h2>System Intelligence</h2>
//                 <p>AI-assisted decision pipeline</p>
//               </div>
//             </div>

//             <div className="pipeline">
//               <div>
//                 <span>01</span>
//                 <strong>Historical Data</strong>
//                 <small>90 days synthetic data</small>
//               </div>

//               <div>
//                 <span>02</span>
//                 <strong>ML Forecast</strong>
//                 <small>Solar · Wind · Demand</small>
//               </div>

//               <div>
//                 <span>03</span>
//                 <strong>PuLP Optimization</strong>
//                 <small>Optimal energy dispatch</small>
//               </div>

//               <div>
//                 <span>04</span>
//                 <strong>Energy Decision</strong>
//                 <small>Renewable + Battery + Diesel</small>
//               </div>
//             </div>
//           </div>
//         </section>

//         <section className="card">
//           <div className="card-header">
//             <div>
//               <h2>24-Hour Energy Forecast</h2>
//               <p>ML-generated renewable generation and demand</p>
//             </div>
//           </div>

//           <div className="table-container">
//             <table>
//               <thead>
//                 <tr>
//                   <th>Hour</th>
//                   <th>Solar Forecast</th>
//                   <th>Wind Forecast</th>
//                   <th>Demand Forecast</th>
//                 </tr>
//               </thead>

//               <tbody>
//                 {forecast.map((row) => (
//                   <tr key={row.hour}>
//                     <td>{row.hour}:00</td>
//                     <td>{row.solar_forecast_kw} kW</td>
//                     <td>{row.wind_forecast_kw} kW</td>
//                     <td>{row.demand_forecast_kw} kW</td>
//                   </tr>
//                 ))}
//               </tbody>
//             </table>
//           </div>
//         </section>

//         <footer>
//           <span>Antarctic Renewable Energy Optimizer v1.0.0</span>
//           <span>Forecasting + Optimization Demo</span>
//         </footer>
//       </main>
//     </div>
//   );
// }

// export default App;
import { useEffect, useMemo, useState } from "react";
import "./App.css";

const API_URL = "http://127.0.0.1:8000";

function App() {
  const [data, setData] = useState(null);
  const [selectedHour, setSelectedHour] = useState(12);
  const [view, setView] = useState("dispatch");
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const [error, setError] = useState("");

  async function loadData(showRefresh = false) {
    try {
      if (showRefresh) {
        setRefreshing(true);
      } else {
        setLoading(true);
      }

      setError("");

      const response = await fetch(`${API_URL}/api/decision`);

      if (!response.ok) {
        throw new Error("Unable to load optimization data.");
      }

      const result = await response.json();
      setData(result);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
      setRefreshing(false);
    }
  }

  useEffect(() => {
    loadData();
  }, []);

  const selectedDispatch = useMemo(() => {
    if (!data?.dispatch) return null;

    return (
      data.dispatch.find(
        (item) => item.hour === selectedHour
      ) || data.dispatch[0]
    );
  }, [data, selectedHour]);

  const selectedForecast = useMemo(() => {
    if (!data?.forecast) return null;

    return (
      data.forecast.find(
        (item) => item.hour === selectedHour
      ) || data.forecast[0]
    );
  }, [data, selectedHour]);

  if (loading) {
    return (
      <div className="screen-center">
        <div>
          <div className="loader"></div>
          <h2>INITIALIZING ENERGY CONTROL</h2>
          <p>Loading ML forecasts and optimization results...</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="screen-center">
        <div className="error-panel">
          <div className="error-icon">!</div>
          <h2>BACKEND CONNECTION ERROR</h2>
          <p>{error}</p>
          <button onClick={() => loadData()}>
            Retry Connection
          </button>
        </div>
      </div>
    );
  }

  const summary = data.summary;

  return (
    <div className="app">

      {/* TOP NAVIGATION */}
      <header className="topbar">

        <div className="brand-area">
          <div className="brand-mark">AE</div>

          <div>
            <div className="brand">
              ANTARCTIC ENERGY OPTIMIZER
            </div>

            <div className="brand-subtitle">
              AI-ASSISTED RENEWABLE ENERGY MANAGEMENT
            </div>
          </div>
        </div>

        <div className="top-actions">

          <div className="system-status">
            <span className="pulse"></span>
            SYSTEM ONLINE
          </div>

          <button
            className="refresh-button"
            onClick={() => loadData(true)}
            disabled={refreshing}
          >
            {refreshing ? "RECALCULATING..." : "↻ RECALCULATE"}
          </button>

        </div>

      </header>


      <main className="dashboard">

        {/* HERO */}

        <section className="hero">

          <div>
            <div className="eyebrow">
              ENERGY OPERATIONS CENTER
            </div>

            <h1>
              Renewable Energy
              <span> Control System</span>
            </h1>

            <p>
              Machine learning forecasting combined with
              mathematical optimization for intelligent energy dispatch.
            </p>
          </div>

          <div className="demo-warning">
            <span>●</span>
            SYNTHETIC DATA MODE
          </div>

        </section>


        {/* KPI STRIP */}

        <section className="kpi-grid">

          <Kpi
            label="Renewable Share"
            value={`${summary.average_renewable_percentage}%`}
            description="24-hour optimized supply"
            icon="↗"
          />

          <Kpi
            label="Diesel Consumption"
            value={`${summary.total_diesel_liters} L`}
            description="Backup generation"
            icon="◆"
          />

          <Kpi
            label="Unmet Demand"
            value={`${summary.total_unmet_demand_kwh} kWh`}
            description="Reliability status"
            icon="✓"
            positive
          />

          <Kpi
            label="Battery SOC"
            value={`${summary.final_battery_soc_pct}%`}
            description="End of forecast period"
            icon="▣"
            warning={summary.final_battery_soc_pct <= 25}
          />

        </section>


        {/* MAIN CONTROL AREA */}

        <section className="main-grid">

          {/* LEFT — CHART */}

          <div className="panel chart-panel">

            <div className="panel-header">

              <div>
                <div className="panel-kicker">
                  24-HOUR FORECAST
                </div>

                <h2>Energy Generation & Demand</h2>

                <p>
                  Select an hour to inspect the optimizer decision.
                </p>
              </div>

              <div className="view-switch">

                <button
                  className={view === "forecast" ? "active" : ""}
                  onClick={() => setView("forecast")}
                >
                  FORECAST
                </button>

                <button
                  className={view === "dispatch" ? "active" : ""}
                  onClick={() => setView("dispatch")}
                >
                  DISPATCH
                </button>

              </div>

            </div>


            <EnergyChart
              forecast={data.forecast}
              dispatch={data.dispatch}
              view={view}
              selectedHour={selectedHour}
              onSelectHour={setSelectedHour}
            />


            <div className="timeline">

              {data.forecast.map((item) => (

                <button
                  key={item.hour}
                  className={
                    selectedHour === item.hour
                      ? "hour active-hour"
                      : "hour"
                  }
                  onClick={() => setSelectedHour(item.hour)}
                >
                  <span>
                    {String(item.hour).padStart(2, "0")}
                  </span>

                  <div
                    className="hour-bar"
                    style={{
                      height: `${Math.max(
                        5,
                        (item.demand_forecast_kw / 320) * 38
                      )}px`,
                    }}
                  ></div>

                </button>

              ))}

            </div>

          </div>


          {/* RIGHT — DECISION */}

          <div className="panel decision-panel">

            <div className="panel-header">

              <div>
                <div className="panel-kicker">
                  OPTIMIZER OUTPUT
                </div>

                <h2>
                  Dispatch Decision
                </h2>
              </div>

              <div className="hour-badge">
                {String(selectedHour).padStart(2, "0")}:00
              </div>

            </div>


            {selectedDispatch && (
              <>

                <div className="decision-main">

                  <div className="decision-demand">
                    <span>Total Demand</span>
                    <strong>
                      {selectedDispatch.demand_kw}
                    </strong>
                    <small>kW</small>
                  </div>

                  <div className="decision-renewable">
                    <span>Renewable Supply</span>
                    <strong>
                      {selectedDispatch.renewable_pct}%
                    </strong>
                  </div>

                </div>


                <DispatchRow
                  label="Solar"
                  value={selectedDispatch.solar_dispatch_kw}
                  max={450}
                  unit="kW"
                  type="solar"
                />

                <DispatchRow
                  label="Wind"
                  value={selectedDispatch.wind_dispatch_kw}
                  max={220}
                  unit="kW"
                  type="wind"
                />

                <DispatchRow
                  label="Battery"
                  value={Math.abs(selectedDispatch.battery_dispatch_kw)}
                  max={150}
                  unit="kW"
                  type="battery"
                  suffix={
                    selectedDispatch.battery_dispatch_kw >= 0
                      ? "DISCHARGE"
                      : "CHARGE"
                  }
                />

                <DispatchRow
                  label="Diesel"
                  value={selectedDispatch.diesel_dispatch_kw}
                  max={450}
                  unit="kW"
                  type="diesel"
                />


                <div className="soc-section">

                  <div className="soc-header">
                    <span>Battery State of Charge</span>
                    <strong>
                      {selectedDispatch.battery_soc_pct}%
                    </strong>
                  </div>

                  <div className="battery">

                    <div
                      className="battery-level"
                      style={{
                        width: `${selectedDispatch.battery_soc_pct}%`,
                      }}
                    ></div>

                  </div>

                  <div className="soc-scale">
                    <span>20%</span>
                    <span>50%</span>
                    <span>80%</span>
                    <span>95%</span>
                  </div>

                </div>


                <div className="decision-status">

                  {selectedDispatch.diesel_dispatch_kw > 0 ? (
                    <>
                      <span className="status-warning">●</span>
                      DIESEL BACKUP ACTIVE
                    </>
                  ) : selectedDispatch.battery_dispatch_kw > 0 ? (
                    <>
                      <span className="status-battery">●</span>
                      BATTERY SUPPORTING LOAD
                    </>
                  ) : (
                    <>
                      <span className="status-good">●</span>
                      RENEWABLE SUPPLY SUFFICIENT
                    </>
                  )}

                </div>

              </>
            )}

          </div>

        </section>


        {/* CURRENT OPERATING CONDITIONS */}

        <section className="lower-grid">

          <div className="panel">

            <div className="panel-header">

              <div>
                <div className="panel-kicker">
                  SELECTED HOUR
                </div>

                <h2>Operating Conditions</h2>
              </div>

            </div>

            {selectedForecast && (

              <div className="conditions-grid">

                <Metric
                  label="Temperature"
                  value={`${selectedForecast.temperature_c} °C`}
                  icon="TEMP"
                />

                <Metric
                  label="Solar Irradiance"
                  value={`${selectedForecast.solar_irradiance_wm2} W/m²`}
                  icon="SOL"
                />

                <Metric
                  label="Wind Speed"
                  value={`${selectedForecast.wind_speed_ms} m/s`}
                  icon="WND"
                />

                <Metric
                  label="Forecast Demand"
                  value={`${selectedForecast.demand_forecast_kw} kW`}
                  icon="LOAD"
                />

              </div>

            )}

          </div>


          <div className="panel">

            <div className="panel-header">

              <div>
                <div className="panel-kicker">
                  AI PIPELINE
                </div>

                <h2>Decision Architecture</h2>
              </div>

              <span className="ai-badge">
                AI + OPTIMIZATION
              </span>

            </div>

            <div className="architecture">

              <ArchitectureStep
                number="01"
                title="Historical Data"
                text="90 days synthetic observations"
              />

              <div className="arrow">→</div>

              <ArchitectureStep
                number="02"
                title="ML Forecast"
                text="Solar · Wind · Demand"
              />

              <div className="arrow">→</div>

              <ArchitectureStep
                number="03"
                title="PuLP Optimizer"
                text="Optimal dispatch"
              />

              <div className="arrow">→</div>

              <ArchitectureStep
                number="04"
                title="Energy Decision"
                text="Renewable + Battery + Diesel"
              />

            </div>

          </div>

        </section>


        {/* DATA TABLE */}

        <section className="panel dispatch-table-panel">

          <div className="panel-header">

            <div>
              <div className="panel-kicker">
                OPTIMIZATION TIMELINE
              </div>

              <h2>24-Hour Dispatch Schedule</h2>
            </div>

            <div className="table-info">
              Click a row to inspect
            </div>

          </div>

          <div className="table-scroll">

            <table>

              <thead>
                <tr>
                  <th>TIME</th>
                  <th>DEMAND</th>
                  <th>SOLAR</th>
                  <th>WIND</th>
                  <th>BATTERY</th>
                  <th>DIESEL</th>
                  <th>SOC</th>
                  <th>RENEWABLE</th>
                </tr>
              </thead>

              <tbody>

                {data.dispatch.map((item) => (

                  <tr
                    key={item.hour}
                    className={
                      selectedHour === item.hour
                        ? "selected-row"
                        : ""
                    }
                    onClick={() => setSelectedHour(item.hour)}
                  >

                    <td>
                      <strong>
                        {String(item.hour).padStart(2, "0")}:00
                      </strong>
                    </td>

                    <td>{item.demand_kw} kW</td>

                    <td className="solar-text">
                      {item.solar_dispatch_kw} kW
                    </td>

                    <td className="wind-text">
                      {item.wind_dispatch_kw} kW
                    </td>

                    <td>
                      {item.battery_dispatch_kw} kW
                    </td>

                    <td className={
                      item.diesel_dispatch_kw > 0
                        ? "diesel-active"
                        : ""
                    }>
                      {item.diesel_dispatch_kw} kW
                    </td>

                    <td>
                      {item.battery_soc_pct}%
                    </td>

                    <td>
                      <span className="renewable-pill">
                        {item.renewable_pct}%
                      </span>
                    </td>

                  </tr>

                ))}

              </tbody>

            </table>

          </div>

        </section>


        <footer>

          <div>
            ANTARCTIC RENEWABLE ENERGY OPTIMIZER
          </div>

          <div>
            ML FORECASTING · PULP OPTIMIZATION · SYNTHETIC DATA
          </div>

        </footer>

      </main>

    </div>
  );
}


/* KPI */

function Kpi({
  label,
  value,
  description,
  icon,
  positive,
  warning,
}) {
  return (
    <div className="kpi-card">

      <div className="kpi-top">

        <span>{label}</span>

        <div
          className={`kpi-icon ${
            positive
              ? "positive"
              : warning
              ? "warning"
              : ""
          }`}
        >
          {icon}
        </div>

      </div>

      <div className="kpi-value">
        {value}
      </div>

      <div className="kpi-description">
        {description}
      </div>

    </div>
  );
}


/* DISPATCH ROW */

function DispatchRow({
  label,
  value,
  max,
  unit,
  type,
  suffix,
}) {
  const width = Math.min(
    100,
    Math.max(0, (value / max) * 100)
  );

  return (
    <div className="dispatch-row">

      <div className="dispatch-label">

        <span className={`source-dot ${type}`}></span>

        <span>{label}</span>

        {suffix && (
          <small>{suffix}</small>
        )}

      </div>

      <div className="dispatch-track">

        <div
          className={`dispatch-fill ${type}`}
          style={{ width: `${width}%` }}
        ></div>

      </div>

      <strong>
        {value} {unit}
      </strong>

    </div>
  );
}


/* METRIC */

function Metric({ label, value, icon }) {
  return (
    <div className="metric">

      <div className="metric-icon">
        {icon}
      </div>

      <div>
        <span>{label}</span>
        <strong>{value}</strong>
      </div>

    </div>
  );
}


/* ARCHITECTURE */

function ArchitectureStep({
  number,
  title,
  text,
}) {
  return (
    <div className="architecture-step">

      <div className="architecture-number">
        {number}
      </div>

      <div>
        <strong>{title}</strong>
        <span>{text}</span>
      </div>

    </div>
  );
}


/* ENERGY CHART */

function EnergyChart({
  forecast,
  dispatch,
  view,
  selectedHour,
  onSelectHour,
}) {
  const width = 900;
  const height = 300;
  const padding = {
    left: 45,
    right: 20,
    top: 20,
    bottom: 40,
  };

  const values =
    view === "forecast"
      ? forecast.flatMap((item) => [
          item.solar_forecast_kw,
          item.wind_forecast_kw,
          item.demand_forecast_kw,
        ])
      : dispatch.flatMap((item) => [
          item.solar_dispatch_kw,
          item.wind_dispatch_kw,
          item.diesel_dispatch_kw,
          Math.abs(item.battery_dispatch_kw),
        ]);

  const maxValue = Math.max(...values, 300);

  const x = (hour) =>
    padding.left +
    (hour / 23) *
      (width - padding.left - padding.right);

  const y = (value) =>
    height -
    padding.bottom -
    (value / maxValue) *
      (height - padding.top - padding.bottom);

  function createPath(data, key) {
    return data
      .map((item, index) => {
        const value = item[key] || 0;

        return `${index === 0 ? "M" : "L"} ${x(
          item.hour
        )} ${y(value)}`;
      })
      .join(" ");
  }

  const series =
    view === "forecast"
      ? [
          {
            key: "solar_forecast_kw",
            label: "Solar",
            className: "chart-solar",
          },
          {
            key: "wind_forecast_kw",
            label: "Wind",
            className: "chart-wind",
          },
          {
            key: "demand_forecast_kw",
            label: "Demand",
            className: "chart-demand",
          },
        ]
      : [
          {
            key: "solar_dispatch_kw",
            label: "Solar",
            className: "chart-solar",
          },
          {
            key: "wind_dispatch_kw",
            label: "Wind",
            className: "chart-wind",
          },
          {
            key: "battery_dispatch_kw",
            label: "Battery",
            className: "chart-battery",
          },
          {
            key: "diesel_dispatch_kw",
            label: "Diesel",
            className: "chart-diesel",
          },
        ];

  return (
    <div className="chart-wrapper">

      <div className="chart-legend">

        {series.map((item) => (
          <div key={item.key}>
            <span className={`legend-dot ${item.className}`}></span>
            {item.label}
          </div>
        ))}

      </div>

      <svg
        viewBox={`0 0 ${width} ${height}`}
        className="energy-chart"
        preserveAspectRatio="none"
      >

        {[0, 1, 2, 3, 4].map((line) => {

          const value =
            (maxValue / 4) * line;

          return (
            <g key={line}>

              <line
                x1={padding.left}
                x2={width - padding.right}
                y1={y(value)}
                y2={y(value)}
                className="grid-line"
              />

              <text
                x="8"
                y={y(value) + 4}
                className="axis-label"
              >
                {Math.round(value)}
              </text>

            </g>
          );
        })}


        {series.map((item) => (

          <path
            key={item.key}
            d={createPath(
              view === "forecast"
                ? forecast
                : dispatch,
              item.key
            )}
            className={`chart-line ${item.className}`}
            fill="none"
          />

        ))}


        <line
          x1={x(selectedHour)}
          x2={x(selectedHour)}
          y1={padding.top}
          y2={height - padding.bottom}
          className="selected-line"
        />


        {Array.from({ length: 24 }).map((_, hour) => (

          <g key={hour}>

            <circle
              cx={x(hour)}
              cy={height - padding.bottom + 14}
              r="9"
              className="hour-selector"
              onClick={() => onSelectHour(hour)}
            />

            <text
              x={x(hour)}
              y={height - 8}
              textAnchor="middle"
              className="hour-label"
            >
              {hour}
            </text>

          </g>

        ))}

      </svg>

    </div>
  );
}

export default App;