"use client";
import { useEffect } from "react";
import { pokreni } from "@/pokret";
import { prijaviUpit } from "./Analitika";

export function Pokret() {
  useEffect(() => pokreni({ naUpit: prijaviUpit }), []);
  return null;
}
