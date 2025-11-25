import { Request, Response, NextFunction } from "express";
import jwt from "jsonwebtoken";
import { config } from "../config";

export function requireAuth(req: Request, res: Response, next: NextFunction) {
  const h = req.headers["authorization"] || "";
  const token = String(h).startsWith("Bearer ") ? String(h).slice(7) : "";
  if (!token) return res.status(401).json({ error: "unauthorized" });
  try {
    jwt.verify(token, config.jwtSecret);
    next();
  } catch {
    res.status(401).json({ error: "invalid_token" });
  }
}