import { Pool } from "pg";
import { config } from "./config";
import { logger } from "./logger";

export let pool: Pool | null = null;

export async function initDb(): Promise<void> {
  if (!config.dbUrl) {
    logger.warn("DATABASE_URL not set; API will run in mock mode if USE_MOCK=1");
    return;
  }
  pool = new Pool({ connectionString: config.dbUrl });
  await pool.query(`
    CREATE TABLE IF NOT EXISTS sources (
      id SERIAL PRIMARY KEY,
      name TEXT NOT NULL,
      reliability INTEGER NOT NULL,
      update_freq_minutes INTEGER NOT NULL,
      last_update TIMESTAMP NULL,
      lineage TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS results (
      id SERIAL PRIMARY KEY,
      source_id INTEGER REFERENCES sources(id),
      event_time TIMESTAMP NOT NULL,
      score DOUBLE PRECISION NOT NULL,
      model_flag INTEGER NOT NULL,
      rule_flag INTEGER NOT NULL,
      src_ip TEXT,
      dst_ip TEXT,
      protocol TEXT,
      action TEXT
    );
    CREATE TABLE IF NOT EXISTS recommendations (
      id SERIAL PRIMARY KEY,
      title TEXT NOT NULL,
      steps TEXT NOT NULL,
      priority INTEGER NOT NULL,
      effort TEXT NOT NULL,
      status TEXT NOT NULL DEFAULT 'pending',
      created_at TIMESTAMP NOT NULL DEFAULT NOW()
    );
  `);
}