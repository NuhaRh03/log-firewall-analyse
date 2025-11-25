import { Router } from "express";
import { pool } from "../db";
import { config } from "../config";
import { mock } from "../mock";

export const recRouter = Router();

recRouter.get("/recommendations", async (req, res) => {
  if (!pool && config.useMock) return res.json(mock.recommendations);
  if (!pool) return res.status(500).json({ error: "db_unavailable" });
  const r = await pool.query("SELECT id,title,steps,priority,effort,status,created_at FROM recommendations ORDER BY priority ASC, created_at DESC");
  res.json(r.rows);
});

recRouter.post("/recommendations/:id/status", async (req, res) => {
  const id = Number(req.params.id);
  const { status } = req.body || {};
  if (!pool && config.useMock) {
    const i = mock.recommendations.findIndex(x=>x.id===id);
    if (i>=0) mock.recommendations[i].status = String(status || "pending");
    return res.json({ ok: true });
  }
  if (!pool) return res.status(500).json({ error: "db_unavailable" });
  await pool.query("UPDATE recommendations SET status=$1 WHERE id=$2", [String(status||"pending"), id]);
  res.json({ ok: true });
});