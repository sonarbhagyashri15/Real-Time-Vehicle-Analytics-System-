
const API_URL = "http://127.0.0.1:5000";

export async function getVehicles() {
  const response = await fetch(`${API_URL}/api/vehicles`);

  if (!response.ok) {
    throw new Error("Unable to fetch vehicle records");
  }

  return await response.json();
}
