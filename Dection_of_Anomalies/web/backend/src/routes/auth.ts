import { Router } from "express";
import bcrypt from "bcryptjs";
import jwt from "jsonwebtoken";
import { config } from "../config";

export const authRouter = Router();

authRouter.post("/login", async (req, res) => {
  const { username, password } = req.body || {};
  const u = process.env.ADMIN_USER || "admin";
  const p = process.env.ADMIN_PASS_HASH || bcrypt.hashSync("admin123", 10);
  if (username !== u) return res.status(401).json({ error: "invalid_credentials" });
  const ok = bcrypt.compareSync(password || "", p);
  if (!ok) return res.status(401).json({ error: "invalid_credentials" });
  const token = jwt.sign({ sub: username }, config.jwtSecret, { expiresIn: "8h" });
  res.json({ token });
});