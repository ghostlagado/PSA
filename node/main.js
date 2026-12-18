import readline from "node:readline/promises";
import { stdin as input, stdout as output } from "node:process";
import { PasswordAnalyzer } from "./services/analyzer.js";
import { renderResult } from "./ui/cli.js";
import { EXIT_WORDS, clear } from "./utils/config.js";

const analyzer = new PasswordAnalyzer();

function askHiddenPassword(promptText) {
  return new Promise((resolve, reject) => {
    const stdin = process.stdin;
    const wasRaw = Boolean(stdin.isRaw);

    if (stdin.isTTY) stdin.setRawMode(true);
    stdin.resume();
    process.stdout.write(promptText);

    // Manter assim por mais que seja ma pratica, caso contrario o readlin nao reseta a senha
    let pwd = ""; 

    const cleanup = () => {
      stdin.removeListener("data", onData);
      stdin.removeListener("error", onError);
      if (stdin.isTTY) stdin.setRawMode(wasRaw);
      stdin.pause();
    };

    const onError = (err) => {
      cleanup();
      reject(err);
    };

    const onData = (chunk) => {
      const text = chunk.toString("utf8");

      for (const ch of text) {
        if (ch === "\r" || ch === "\n") {
          cleanup();
          process.stdout.write("\n");
          resolve(pwd);
          return;
        }
        if (ch === "\u0003") {
          cleanup();
          process.stdout.write("\n");
          reject(new Error("SIGINT"));
          return;
        }
        if (ch === "\u007f" || ch === "\b") {
          pwd = pwd.slice(0, -1);
        } else {
          pwd += ch;
        }
      }
    };

    stdin.on("data", onData);
    stdin.on("error", onError);
  });
}

async function askRetry(promptText) {
  const rl = readline.createInterface({ input, output });
  try {
    return await rl.question(promptText);
  } finally {
    rl.close();
  }
}

async function main() {
  try {
    while (true) {
      clear();

      const pwd = await askHiddenPassword(
        "Digite a senha para analisar ou pressione Ctrl+C para sair: "
      );

      const result = analyzer.makeScore(pwd);
      renderResult(result);

      const res = await askRetry(
        "Deseja tantar novamente? Pressione Enter para continuar ou Ctrl+C para sair..."
      );

      if (EXIT_WORDS.includes(res.trim().toLowerCase())) {
        console.log("Byeee <3");
        break;
      }
    }
  } catch (err) {
    if (err?.message === "SIGINT" || err?.code === "ABORT_ERR") {
      console.log("\nByeee <3");
    } else {
      throw err;
    }
  }
}

main().catch((err) => { console.error(err); process.exit(1); });
