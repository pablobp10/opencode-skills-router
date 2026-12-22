#!/usr/bin/env node
// Tests unitarios del recorte y del enrutado adaptativo del listado de skills.
import { adaptiveListing, queryOf, shortenListing } from "../lib/listing.js";

const sqlDesc = "Hunting skill for sql injection vulnerabilities. Built from many public bug bounty reports. " +
  "Use when testing an application for SQLi, NoSQL operator injection, ORM raw fragments, or WAF bypass. " +
  "Covers time-based blind injection and second-order cases.";
const gitDesc = "Git branching, commit conventions and conflict resolution. Use when committing, rebasing or resolving a conflict.";

const skill = (id, desc) => `<skill>\n    <id>${id}</id>\n    <name>${id}</name>\n    <description>${desc}</description>\n  </skill>`;
const listing = `<available_skills>\n  ${skill("hunt-sqli", sqlDesc)}\n  ${skill("git-workflow", gitDesc)}\n  ${skill("tiny", "Short helper.")}\n</available_skills>`;

const checks = [];
const check = (name, ok) => checks.push([name, ok]);

const short = shortenListing(listing, 160, 100);
check("recorte: conserva todos los ids", ["hunt-sqli", "git-workflow", "tiny"].every((id) => short.includes(`<id>${id}</id>`)));
check("recorte: mantiene el bloque", short.startsWith("<available_skills>") && short.endsWith("</available_skills>"));
check("recorte: cada skill conserva descripción", (short.match(/<description>[\s\S]*?<\/description>/g) || []).length === 3);
check("recorte: ahorra caracteres", short.length < listing.length);
check("recorte: sin entidades XML a medias", !/&[a-z0-9#]*</i.test(short));

const adaptive = adaptiveListing(listing, "sql injection on a login form", { ratio: 0.6, minK: 1, restCap: 60 });
check("adaptativo: conserva todos los ids", ["hunt-sqli", "git-workflow", "tiny"].every((id) => adaptive.includes(`<id>${id}</id>`)));
check("adaptativo: la skill relevante conserva la descripción completa", adaptive.includes(sqlDesc));
check("adaptativo: las no relevantes se acortan", !adaptive.includes(gitDesc) && adaptive.includes("…"));
check("adaptativo: mantiene el bloque", adaptive.startsWith("<available_skills>") && adaptive.endsWith("</available_skills>"));
check("adaptativo: ahorra caracteres", adaptive.length < listing.length);

const lean = adaptiveListing(listing, "sql injection on a login form", { ratio: 0.6, minK: 1 });
check("adaptativo compacto: solo la relevante conserva descripción", (lean.match(/<description>/g) || []).length === 1 && lean.includes(sqlDesc));
check("adaptativo compacto: una línea por skill", (lean.match(/<skill>/g) || []).length === 3 && !lean.includes("\n    <id>"));
check("adaptativo compacto: más pequeño que el no compacto", lean.length < adaptive.length);
check("adaptativo compacto: conserva todos los ids", ["hunt-sqli", "git-workflow", "tiny"].every((id) => lean.includes(`<id>${id}</id>`)));

const noQuery = adaptiveListing(listing, "");
check("adaptativo sin consulta: cae al recorte estático", noQuery.length < listing.length && noQuery.includes("<id>hunt-sqli</id>"));

check("queryOf: prompt directo", queryOf({ prompt: "hola" }) === "hola");
check("queryOf: último mensaje de usuario", queryOf({ messages: [{ role: "user", text: "primero" }, { role: "assistant", text: "respuesta" }, { role: "user", text: "segundo" }] }) === "segundo");
check("queryOf: partes de contenido", queryOf({ messages: [{ role: "user", content: [{ type: "text", text: "desde partes" }] }] }) === "desde partes");
check("queryOf: sin consulta", queryOf({ agent: "build" }) === "");

let failed = 0;
for (const [name, ok] of checks) {
  console.log(`${ok ? "✓" : "✗"} ${name}`);
  if (!ok) failed++;
}
console.log(`\n${checks.length - failed}/${checks.length} correctos · listado ${listing.length} -> recorte ${short.length} · adaptativo ${adaptive.length}`);
process.exit(failed ? 1 : 0);
