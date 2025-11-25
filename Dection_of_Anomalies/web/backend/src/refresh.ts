import { config } from "./config";
import { pool } from "./db";

export function startRefreshLoop(): void {
  setInterval(async () => {
    if (pool) {
      await pool.query("UPDATE sources SET last_update = NOW() WHERE TRUE");
    }
  }, config.refreshMinutes * 60 * 1000);
}