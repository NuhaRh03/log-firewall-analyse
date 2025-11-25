import { Router } from "express";
import { pool } from "../db";
import { config } from "../config";
import { mock } from "../mock";

export const sourcesRouter = Router();

sourcesRouter.get("/sources", async (req, res) => {
  if (!pool && config.useMock) return res.json(mock.sources);
  if (!pool) return res.status(500).json({ error: "db_unavailable" });
  const r = await pool.query("SELECT id,name,reliability,update_freq_minutes,last_update,lineage FROM sources ORDER BY id");
  res.json(r.rows);
});