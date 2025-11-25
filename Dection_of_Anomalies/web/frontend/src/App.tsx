import React, { useEffect, useState } from "react";
import { Routes, Route, Navigate, useNavigate } from "react-router-dom";
import Login from "./pages/Login";
import Dashboard from "./pages/Dashboard";

export default function App() {
  const [token, setToken] = useState<string>(localStorage.getItem("token")||"");
  const nav = useNavigate();
  useEffect(() => { if (!token) nav("/login"); }, [token]);
  return (
    <Routes>
      <Route path="/login" element={<Login onLogin={(t)=>{localStorage.setItem("token", t); setToken(t); nav("/");}} />} />
      <Route path="/" element={token ? <Dashboard /> : <Navigate to="/login" />} />
    </Routes>
  );
}