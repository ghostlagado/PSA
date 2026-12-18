import boxen from "boxen";
import Table from "cli-table3";
import pc from "picocolors";
import { LEVEL_STYLES, SCENARIO_LABELS } from "../utils/config.js";

function paint(color, text) {
  return typeof pc[color] === "function" ? pc[color](text) : text;
}

export function buildScoreBar(score, width = 20, color = "yellow") {
  const filled = Math.trunc((score / 100) * width);
  const empty = width - filled;
  return paint(color, "█".repeat(filled)) + pc.gray("░".repeat(empty));
}

export function renderResult(result) {
  const score = result.score;
  const level = result.level;
  const reasons = result.reasons ?? [];
  const bruteForce = result.brute_force ?? {};

  const { color, label } = LEVEL_STYLES[level] ?? {
    color: "white",
    label: String(level).toUpperCase(),
  };

  const bar = buildScoreBar(score, 20, color);
  const lines = [
    pc.bold("PSA · Password Strength Analyzer"),
    "",
    `Força: ${bar}  ${score}/100  ${pc.bold(paint(color, `(${label})`))}`,
  ];

  if (bruteForce && Object.keys(bruteForce).length > 0) {
    const entropy = bruteForce.entropy_bits ?? 0;
    const charset = bruteForce.charset_size ?? 0;
    lines.push(
      pc.dim("Entropia: ") +
        pc.cyan(pc.bold(`${entropy} bits`)) +
        pc.dim("  |  Alfabeto: ") +
        pc.cyan(pc.bold(`${charset} chars`))
    );
  }

  console.log(
    boxen(lines.join("\n"), {
      title: pc.bold("PSA · Password Strength Analyzer"),
      titleAlignment: "left",
      borderColor: color,
      borderStyle: "round",
      padding: { top: 1, bottom: 1, left: 2, right: 2 },
    })
  );

  const scenarios = bruteForce.scenarios ?? {};
  if (Object.keys(scenarios).length > 0) {
    const table = new Table({
      head: [pc.cyan("Cenário"), pc.cyan("Tempo estimado")],
      style: { head: [], border: [] },
    });

    for (const [key, data] of Object.entries(scenarios)) {
      const name = SCENARIO_LABELS[key] ?? key;
      const humanTime = data?.human ?? "—";
      table.push([name, pc.bold(humanTime)]);
    }

    console.log(table.toString());
  }

  if (reasons.length > 0) {
    console.log(pc.yellow(pc.bold("Pontos de atenção: ")));
    for (const reason of reasons) {
      console.log(`  ${pc.yellow("•")} ${reason}`);
    }
  } else {
    console.log(pc.green(pc.bold("✔ Nenhum ponto fraco óbvio encontrado.")));
  }
}
