
/*
This file is a small helper 
function whose only job is 
to send experiment events 
from your React frontend 
to your FastAPI backend. 
I'll explain every line.
*/
const API_BASE_URL = "http://127.0.0.1:8000";

export async function logExperimentEvent(eventData) {
  const response = await fetch(
    `${API_BASE_URL}/experiments/events`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(eventData),
    }
  );

  if (!response.ok) {
    throw new Error("Could not log experiment event");
  }

  return response.json();
}