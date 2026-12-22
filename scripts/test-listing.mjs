#!/usr/bin/env node
// Test unitario del recorte de <available_skills>: ids intactos, XML válido y ahorro real.
import { shortenListing } from "../lib/listing.js";

const desc = "Hunting skill for sql injection vulnerabilities. Built from many public bug bounty reports. " +
  "Use when testing an application for SQLi, NoSQL operator injection, ORM raw fragments, or WAF bypass. " +
  "Covers time-based blind injection and second-order cases.";

const listing = `<available_skills>
<skill>
<id>hunt-sqli</id>
<name>hunt-sqli</name>
<description>${desc}</description>
</skill>
<skill>
<id>git-workflow</id>
<name>git-workflow</name>
<description>Git branching, commit conventions and conflict resolution. Use when committing, rebasing or resolving a conflict.</description>
</skill>
<skill>
<id>tiny</id>
<name>tiny</name>
<description>Short helper.</description>
</skill>
</available_skills>`;

const out = shortenListing(listing, 160, 100);

const checks = [
  ["conserva todos los ids", ["hunt-sqli", "git-workflow", "tiny"].every((id) => out.includes(`<id>${id}</id>`))],
  ["mantiene el bloque completo", out.startsWith("<available_skills>") && out.endsWith("</available_skills>")],
  ["cada skill conserva su descripción", (out.match(/<description>[\s\S]*?<\/description>/g) || []).length === 3],
  ["ahorra caracteres", out.length < listing.length],
  ["no deja entidades XML a medias", !/&[a-z0-9#]*</i.test(out)],
  ["la descripción corta no está vacía", !out.includes("<description></description>")],
];

let failed = 0;
for (const [name, ok] of checks) {
  console.log(`${ok ? "✓" : "✗"} ${name}`);
  if (!ok) failed++;
}
console.log(`\n${listing.length} -> ${out.length} chars`);
process.exit(failed ? 1 : 0);
