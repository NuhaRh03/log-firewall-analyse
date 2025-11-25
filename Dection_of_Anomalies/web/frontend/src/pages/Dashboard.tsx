import React, { useEffect, useMemo, useState } from "react";
import api from "../api";
import { Line } from "react-chartjs-2";
import { Chart, LineElement, PointElement, LinearScale, TimeScale, Tooltip, Legend, CategoryScale } from "chart.js";
Chart.register(LineElement, PointElement, LinearScale, TimeScale, Tooltip, Legend, CategoryScale);

type Result = { id:number; event_time:string; score:number; model_flag:number; rule_flag:number; src_ip:string; dst_ip:string; protocol:string; action:string; source_id:number };
type Source = { id:number; name:string; reliability:number; update_freq_minutes:number; last_update:string; lineage:string };
type Rec = { id:number; title:string; steps:string; priority:number; effort:string; status:string; created_at:string };

export default function Dashboard(){
  const [results, setResults] = useState<Result[]>([]);
  const [sources, setSources] = useState<Source[]>([]);
  const [recs, setRecs] = useState<Rec[]>([]);
  const [filter, setFilter] = useState<{source_id?:string; action?:string; protocol?:string; sort?:string}>({ sort: "score_desc" });

  const load = async () => {
    const r = await api.get("/results", { params: filter });
    const s = await api.get("/sources");
    const c = await api.get("/recommendations");
    setResults(r.data);
    setSources(s.data);
    setRecs(c.data);
  };
  useEffect(()=>{ load(); }, [JSON.stringify(filter)]);

  const chartData = useMemo(()=>({
    labels: results.map(r=>r.event_time),
    datasets: [{ label: "Anomaly Score", data: results.map(r=>r.score), borderColor: "#2563eb" }]
  }), [results]);

  const metrics = useMemo(()=>({
    total: results.length,
    modelAlerts: results.filter(r=>r.model_flag===1).length,
    ruleAlerts: results.filter(r=>r.rule_flag===1).length,
  }), [results]);

  const updateRec = async (id:number, status:string) => {
    await api.post(`/recommendations/${id}/status`, { status });
    setRecs(recs.map(x=> x.id===id ? { ...x, status } : x));
  };

  const exportResults = async () => {
    const r = await api.get("/export/results.csv", { responseType: "blob" });
    const url = URL.createObjectURL(r.data);
    const a = document.createElement("a");
    a.href = url;
    a.download = "results.csv";
    a.click();
    URL.revokeObjectURL(url);
  };

  return (
    <div style={{ padding: 16 }}>
      <h2>Firewall Anomaly Dashboard</h2>
      <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
        <select value={filter.source_id||""} onChange={e=>setFilter({ ...filter, source_id: e.target.value||undefined })}>
          <option value="">All Sources</option>
          {sources.map(s=> <option key={s.id} value={s.id}>{s.name}</option>)}
        </select>
        <select value={filter.action||""} onChange={e=>setFilter({ ...filter, action: e.target.value||undefined })}>
          <option value="">All Actions</option>
          <option value="allow">allow</option>
          <option value="deny">deny</option>
          <option value="accept">accept</option>
          <option value="drop">drop</option>
        </select>
        <select value={filter.protocol||""} onChange={e=>setFilter({ ...filter, protocol: e.target.value||undefined })}>
          <option value="">All Protocols</option>
          <option value="tcp">tcp</option>
          <option value="udp">udp</option>
        </select>
        <select value={filter.sort||""} onChange={e=>setFilter({ ...filter, sort: e.target.value||undefined })}>
          <option value="score_desc">Score Desc</option>
          <option value="time_desc">Time Desc</option>
        </select>
        <button onClick={exportResults}>Export Results</button>
      </div>

      <div style={{ display: "grid", gridTemplateColumns: "1fr", gap: 16 }}>
        <div style={{ background: "#f9fafb", padding: 12 }}>
          <Line data={chartData} />
        </div>
        <div style={{ display: "flex", gap: 12, flexWrap: "wrap" }}>
          <div style={{ flex: 1, minWidth: 180, background: "#f1f5f9", padding: 12 }}>Total: {metrics.total}</div>
          <div style={{ flex: 1, minWidth: 180, background: "#f1f5f9", padding: 12 }}>Model Alerts: {metrics.modelAlerts}</div>
          <div style={{ flex: 1, minWidth: 180, background: "#f1f5f9", padding: 12 }}>Rule Alerts: {metrics.ruleAlerts}</div>
        </div>

        <div style={{ background: "#f9fafb", padding: 12 }}>
          <h3>Data Sources</h3>
          <table style={{ width: "100%" }}>
            <thead><tr><th>Name</th><th>Reliability</th><th>Update Freq</th><th>Last Update</th><th>Lineage</th></tr></thead>
            <tbody>
              {sources.map(s=> (
                <tr key={s.id}>
                  <td>{s.name}</td>
                  <td>{s.reliability}%</td>
                  <td>{s.update_freq_minutes}m</td>
                  <td>{s.last_update ? new Date(s.last_update).toLocaleString() : ""}</td>
                  <td>{s.lineage}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        <div style={{ background: "#f9fafb", padding: 12 }}>
          <h3>Actionable Recommendations</h3>
          {recs.map(r=> (
            <div key={r.id} style={{ border: "1px solid #e5e7eb", padding: 8, marginBottom: 8 }}>
              <div style={{ display: "flex", justifyContent: "space-between" }}>
                <strong>{r.title}</strong>
                <span>Priority {r.priority} • Effort {r.effort}</span>
              </div>
              <div>{r.steps}</div>
              <div style={{ display: "flex", gap: 8, marginTop: 8 }}>
                <span>Status: {r.status}</span>
                <button onClick={()=>updateRec(r.id, "in_progress")}>Start</button>
                <button onClick={()=>updateRec(r.id, "completed")}>Complete</button>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}