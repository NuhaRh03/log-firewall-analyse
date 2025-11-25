import dotenv from "dotenv";
dotenv.config();

export const config = {
  port: Number(process.env.PORT || 3000),
  jwtSecret: String(process.env.JWT_SECRET || "change_me"),
  dbUrl: process.env.DATABASE_URL || "",
  refreshMinutes: Number(process.env.REFRESH_INTERVAL_MINUTES || 5),
  useMock: process.env.USE_MOCK === "1",
};