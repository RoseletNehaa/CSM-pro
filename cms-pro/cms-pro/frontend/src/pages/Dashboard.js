import { useEffect, useState } from "react";
import API from "../services/api";

export default function Dashboard() {
  const [complaints, setComplaints] = useState([]);

  useEffect(() => {
    API.get("complaints/")
      .then((res) => setComplaints(res.data))
      .catch(() => alert("Login required"));
  }, []);

  return (
    <div style={{ padding: "30px" }}>
      <h2>Dashboard</h2>

      {complaints.length === 0 && <p>No complaints found.</p>}

      {complaints.map((c) => (
        <div
          key={c.id}
          style={{
            border: "1px solid black",
            margin: "10px 0",
            padding: "10px",
            borderRadius: "8px",
          }}
        >
          <h3>{c.title}</h3>
          <p><b>Status:</b> {c.status}</p>
          <p><b>Priority:</b> {c.priority}</p>
          <p><b>Category:</b> {c.category}</p>
        </div>
      ))}
    </div>
  );
}
