import { useEffect, useState } from "react";
import type { FormEvent } from "react";
import {
  createDevice,
  getHealth,
  listDevices,
  updateDeviceStatus,
} from "./api/devices";
import type { Device, DeviceCreate } from "./api/devices";
import "./App.css";

const emptyDevice: DeviceCreate = {
  device_id: "",
  name: "",
  device_type: "router",
  ip_address: "",
  status: "online",
  location: "",
};

function App() {
  const [health, setHealth] = useState("checking");
  const [devices, setDevices] = useState<Device[]>([]);
  const [form, setForm] = useState<DeviceCreate>(emptyDevice);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  async function loadDevices() {
    setLoading(true);
    setError("");
    try {
      setDevices(await listDevices());
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Could not load devices");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    getHealth()
      .then((result) => setHealth(result.status))
      .catch(() => setHealth("offline"));
    void loadDevices();
  }, []);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    try {
      await createDevice(form);
      setForm(emptyDevice);
      await loadDevices();
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Could not add device");
    }
  }

  async function toggleStatus(device: Device) {
    setError("");
    try {
      await updateDeviceStatus(
        device.device_id,
        device.status === "online" ? "offline" : "online",
      );
      await loadDevices();
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Could not update device");
    }
  }

  return (
    <main>
      <header>
        <div>
          <p className="eyebrow">Network operations</p>
          <h1>NetPulse</h1>
        </div>
        <span className={`health health-${health}`}>API: {health}</span>
      </header>

      {error && <p className="error" role="alert">{error}</p>}

      <section className="panel">
        <h2>Add device</h2>
        <form onSubmit={handleSubmit}>
          <input
            required
            aria-label="Device ID"
            placeholder="Device ID"
            value={form.device_id}
            onChange={(event) => setForm({ ...form, device_id: event.target.value })}
          />
          <input
            required
            aria-label="Name"
            placeholder="Name"
            value={form.name}
            onChange={(event) => setForm({ ...form, name: event.target.value })}
          />
          <select
            aria-label="Device type"
            value={form.device_type}
            onChange={(event) =>
              setForm({ ...form, device_type: event.target.value as DeviceCreate["device_type"] })
            }
          >
            <option value="router">Router</option>
            <option value="switch">Switch</option>
            <option value="server">Server</option>
          </select>
          <input
            required
            aria-label="IP address"
            placeholder="IP address"
            value={form.ip_address}
            onChange={(event) => setForm({ ...form, ip_address: event.target.value })}
          />
          <input
            aria-label="Location"
            placeholder="Location"
            value={form.location}
            onChange={(event) => setForm({ ...form, location: event.target.value })}
          />
          <button type="submit">Add device</button>
        </form>
      </section>

      <section className="panel">
        <h2>Devices</h2>
        {loading ? (
          <p>Loading devices...</p>
        ) : (
          <div className="table-wrap">
            <table>
              <thead>
                <tr>
                  <th>ID</th>
                  <th>Name</th>
                  <th>Type</th>
                  <th>IP address</th>
                  <th>Location</th>
                  <th>Status</th>
                  <th>Action</th>
                </tr>
              </thead>
              <tbody>
                {devices.map((device) => (
                  <tr key={device.device_id}>
                    <td>{device.device_id}</td>
                    <td>{device.name}</td>
                    <td>{device.device_type}</td>
                    <td>{device.ip_address}</td>
                    <td>{device.location || "-"}</td>
                    <td>
                      <span className={`status status-${device.status}`}>
                        {device.status}
                      </span>
                    </td>
                    <td>
                      <button
                        type="button"
                        onClick={() => void toggleStatus(device)}
                      >
                        Set {device.status === "online" ? "offline" : "online"}
                      </button>
                    </td>
                  </tr>
                ))}
                {!devices.length && (
                  <tr>
                    <td colSpan={7}>No devices registered.</td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </main>
  );
}

export default App;
