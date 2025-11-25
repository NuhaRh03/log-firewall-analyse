import express from "express";
import cors from "cors";
import helmet from "helmet";
import { config } from "./config";
import { logger } from "./logger";
import { initDb } from "./db";
import { requireAuth } from "./middleware/auth";
import { authRouter } from "./routes/auth";
import { sourcesRouter } from "./routes/sources";
import { resultsRouter } from "./routes/results";
import { recRouter } from "./routes/recommendations";
import { exportRouter } from "./routes/export";
import { startRefreshLoop } from "./refresh";

const app = express();
app.use(helmet());
app.use(cors());
app.use(express.json());

app.use("/api", authRouter);
app.use("/api", requireAuth, sourcesRouter);
app.use("/api", requireAuth, resultsRouter);
app.use("/api", requireAuth, recRouter);
app.use("/api", requireAuth, exportRouter);

initDb().then(() => {
  startRefreshLoop();
  app.listen(config.port, () => logger.info(`backend_port=${config.port}`));
});