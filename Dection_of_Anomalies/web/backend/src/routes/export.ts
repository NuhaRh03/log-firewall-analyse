import { Router } from "express";
import { pool } from "../db";
import { config } from "../config";
import { mock } from "../mock";

export const exportRouter = Router();

exportRouter.get("/export/results.csv", async (req, res) => {
  const rows = !pool && config.useMock ? mock.results : (await pool!.query("SELECT id,source_id,event_time,score,model_flag,rule_flag,src_ip,dst_ip,protocol,action FROM results ORDER BY event_time DESC LIMIT 500")).rows;
  const header = ["id","source_id","event_time","score","model_flag","rule_flag","src_ip","dst_ip","protocol","action"];
  const csv = [header.join(",")].concat(rows.map((r:any)=>header.map(h=>r[h]).join(","))).join("\n");
  res.setHeader("Content-Type", "text/csv");
  res.setHeader("Content-Disposition", "attachment; filename=results.csv");
  res.send(csv);
});