// Adds or removes the faint picture in VS Code's stylesheet. No VS Code API in here.
const fs = require("fs");
const path = require("path");

const START = "\n/* mimi-background:start */\n";
const END = "\n/* mimi-background:end */\n";
const BLOCK = /\n\/\* mimi-background:start \*\/\n[\s\S]*?\n\/\* mimi-background:end \*\/\n/g;

function cssPath(appRoot) {
  return path.join(appRoot, "out", "vs", "workbench", "workbench.desktop.main.css");
}

function block(imagePath, opacity) {
  const safe = Math.min(0.4, Math.max(0.02, Number(opacity) || 0.1));
  const data = fs.readFileSync(imagePath).toString("base64");
  return (
    START +
    '.monaco-workbench::after{content:"";position:fixed;inset:0;' +
    `pointer-events:none;z-index:100000;opacity:${safe};` +
    `background:url("data:image/jpeg;base64,${data}") center/cover no-repeat}` +
    END
  );
}

// wanted: the block to have in the file, or "" for none. Returns true if the file changed.
function update(target, wanted) {
  const current = fs.readFileSync(target, "utf8");
  const next = current.replace(BLOCK, "") + wanted;
  if (next === current) return false;
  const temporary = target + ".mimi-tmp";
  fs.writeFileSync(temporary, next, "utf8");
  fs.renameSync(temporary, target);
  return true;
}

module.exports = { cssPath, block, update };
