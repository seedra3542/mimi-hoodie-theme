// VS Code runs this after the extension is uninstalled: take the picture back out.
const fs = require("fs");
const path = require("path");
const { update } = require("./background");

try {
  update(fs.readFileSync(path.join(__dirname, "css-path.txt"), "utf8").trim(), "");
} catch (error) {
  console.error(`Mimi background was not removed: ${error.message}`);
}
