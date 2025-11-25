import { Router } from "express";
import { pool } from "../db";
import { config } from "../config";
import { mock } from "../mock";

export const resultsRouter = Router();

resultsRouter.get("/results", async (req, res) => {
  const { source_id, action, protocol, sort } = req.query;
  if (!pool && config.useMock) {
    let data = mock.results.slice();
    if (source_id) data = data.filter(x => String(x.source_id) === String(source_id));
    if (action) data = data.filter(x => x.action === action);
    if (protocol) data = data.filter(x => x.protocol === protocol);
    if (sort === "score_desc") data.sort((a,b)=>b.score-a.score);
    return res.json(data);
  }
  if (!pool) return res.status(500).json({ error: "db_unavailable" });
  const clauses: string[] = [];
  const params: any[] = [];
  if (source_id) { params.push(Number(source_id)); clauses.push(`source_id=$${params.length}`); }
  if (action) { params.push(String(action)); clauses.push(`action=$${params.length}`); }
  if (protocol) { params.push(String(protocol)); clauses.push(`protocol=$${params.length}`); }
  const where = clauses.length ? `WHERE ${clauses.join(" AND ")}` : "";
  const order = sort === "score_desc" ? "ORDER BY score DESC" : "ORDER BY event_time DESC";
  const q = `SELECT id,source_id,event_time,score,model_flag,rule_flag,src_ip,dst_ip,protocol,action FROM results ${where} ${order} LIMIT 1000`;
  const r = await pool.query(q, params);
  res.json(r.rows);
});

resultsRouter.get("/metrics", async (req, res) => {
  if (!pool && config.useMock) {
    const total = mock.results.length;
    const modelAlerts = mock.results.filter(r=>r.model_flag===1).length;
    const ruleAlerts = mock.results.filter(r=>r.rule_flag===1).length;
    return res.json({ total, modelAlerts, ruleAlerts });
  }
  if (!pool) return res.status(500).json({ error: "db_unavailable" });
  const r = await pool.query("SELECT COUNT(*)::int AS total, SUM(CASE WHEN model_flag=1 THEN 1 ELSE 0 END)::int AS modelAlerts, SUM(CASE WHEN rule_flag=1 THEN 1 ELSE 0 END)::int AS ruleAlerts FROM results");
  res.json(r.rows[0]);
});