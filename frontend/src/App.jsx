
import { useEffect, useState } from "react";
import { getVehicles } from "./api";
import "./App.css";

function App() {
  const [vehicles, setVehicles] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const loadVehicles = async () => {
    try {
      setLoading(true);
      setError("");

      const data = await getVehicles();

      const records = Array.isArray(data)
        ? data
        : data.vehicles || data.records || [];

      setVehicles(records);
    } catch (err) {
      setError("Backend connection failed. Please start Flask server.");
      setVehicles([]);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadVehicles();
  }, []);

  const getType = (vehicle) =>
    String(vehicle.vehicle_type || "").toLowerCase();

  const totalVehicles = vehicles.length;

  const cars = vehicles.filter(v =>
    ["car", "cars"].includes(getType(v))
  ).length;

  const motorcycles = vehicles.filter(v =>
    ["motorcycle", "motorbike", "bike"].includes(getType(v))
  ).length;

  const trucks = vehicles.filter(v =>
    ["truck", "trucks"].includes(getType(v))
  ).length;

  const buses = vehicles.filter(v =>
    ["bus", "buses"].includes(getType(v))
  ).length;

  const colorCounts = {};

  vehicles.forEach((vehicle) => {
    const color = vehicle.color || "Unknown";
    colorCounts[color] = (colorCounts[color] || 0) + 1;
  });

  const colors = [
    "#3b82f6",
    "#f59e0b",
    "#10b981",
    "#ef4444",
    "#8b5cf6",
    "#ec4899",
    "#64748b"
  ];

  return (
    <div className="dashboard">

      <header className="topbar">
        <div>
          <h2>Vehicle Analytics</h2>
          <p>Real-Time Vehicle Detection Dashboard</p>
        </div>

        <button className="refresh-btn" onClick={loadVehicles}>
          ↻ Refresh Data
        </button>
      </header>

      <main className="main-content">

        <section className="welcome-section">
          <div>
            <h1>Dashboard Overview</h1>
            <p>Monitor detected vehicles and their colours</p>
          </div>

          <span className="live-status">
            <span className="live-dot"></span>
            Live Data
          </span>
        </section>

        {error && (
          <div className="error-message">{error}</div>
        )}

        {loading ? (
          <div className="loading">
            Loading vehicle data...
          </div>
        ) : (
          <>
            {/* Vehicle Statistics */}

            <section className="stats-grid">

              <div className="stat-card total">
                <div className="stat-icon">🚘</div>
                <p>Total Vehicles</p>
                <h2>{totalVehicles}</h2>
                <span>All detected vehicles</span>
              </div>

              <div className="stat-card car">
                <div className="stat-icon">🚗</div>
                <p>Cars</p>
                <h2>{cars}</h2>
                <span>Detected cars</span>
              </div>

              <div className="stat-card motorcycle">
                <div className="stat-icon">🏍️</div>
                <p>Motorcycles</p>
                <h2>{motorcycles}</h2>
                <span>Detected motorcycles</span>
              </div>

              <div className="stat-card truck">
                <div className="stat-icon">🚚</div>
                <p>Trucks</p>
                <h2>{trucks}</h2>
                <span>Detected trucks</span>
              </div>

            </section>

            {/* Colour and Vehicle Summary */}

            <section className="content-grid">

              <div className="panel">
                <div className="panel-heading">
                  <div>
                    <h2>Vehicle Colours</h2>
                    <p>Colour-wise vehicle distribution</p>
                  </div>
                  <span className="panel-icon">🎨</span>
                </div>

                {Object.keys(colorCounts).length === 0 ? (
                  <p className="empty-text">
                    No colour data available
                  </p>
                ) : (
                  Object.entries(colorCounts).map(([color, count], index) => (
                    <div className="color-row" key={color}>

                      <div className="color-info">
                        <span
                          className="color-dot"
                          style={{
                            backgroundColor: color.toLowerCase()
                          }}
                        ></span>

                        <span>{color}</span>
                        <strong>{count}</strong>
                      </div>

                      <div className="progress-bg">
                        <div
                          className="progress-fill"
                          style={{
                            width: `${(count / totalVehicles) * 100}%`,
                            backgroundColor: colors[index % colors.length]
                          }}
                        ></div>
                      </div>

                    </div>
                  ))
                )}
              </div>

              <div className="panel vehicle-summary">
                <div className="panel-heading">
                  <div>
                    <h2>Vehicle Summary</h2>
                    <p>Vehicle type distribution</p>
                  </div>

                  <span className="panel-icon">📊</span>
                </div>

                <div className="summary-item">
                  <span>🚗 Cars</span>
                  <strong>{cars}</strong>
                </div>

                <div className="summary-item">
                  <span>🏍️ Motorcycles</span>
                  <strong>{motorcycles}</strong>
                </div>

                <div className="summary-item">
                  <span>🚚 Trucks</span>
                  <strong>{trucks}</strong>
                </div>

                <div className="summary-item">
                  <span>🚌 Buses</span>
                  <strong>{buses}</strong>
                </div>

              </div>

            </section>
          </>
        )}

        <footer>
          Vehicle Analytics System | Powered by YOLO & PostgreSQL
        </footer>

      </main>
    </div>
  );
}

export default App;
