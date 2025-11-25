import React, { useState } from "react";
import api from "../api";

export default function Login({ onLogin }: { onLogin: (t: string)=>void }) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [err, setErr] = useState("");
  const submit = async () => {
    try {
      const r = await api.post("/login", { username, password });
      onLogin(r.data.token);
    } catch (e:any) {
      setErr("Login failed");
    }
  };
  return (
    <div style={{ display: "flex", height: "100vh", alignItems: "center", justifyContent: "center" }}>
      <div style={{ width: 320 }}>
        <h2>Sign In</h2>
        <input placeholder="Username" value={username} onChange={e=>setUsername(e.target.value)} style={{ width: "100%", marginBottom: 8 }} />
        <input placeholder="Password" type="password" value={password} onChange={e=>setPassword(e.target.value)} style={{ width: "100%", marginBottom: 8 }} />
        <button onClick={submit} style={{ width: "100%" }}>Login</button>
        {err && <div style={{ color: "red" }}>{err}</div>}
      </div>
    </div>
  );
}