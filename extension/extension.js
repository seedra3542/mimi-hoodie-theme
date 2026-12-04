// Keeps the background in place: checks on every start and when the settings change.
const fs = require("fs");
const path = require("path");
const vscode = require("vscode");
const background = require("./background");

const SECTION = "mimiHoodie.background";

async function sync(context) {
  const settings = vscode.workspace.getConfiguration(SECTION);
  try {
    const target = background.cssPath(vscode.env.appRoot);
    // uninstall.js has no VS Code API, so leave it a note saying which file to clean.
    fs.writeFileSync(path.join(context.extensionPath, "css-path.txt"), target, "utf8");
    const wanted = settings.get("enabled")
      ? background.block(path.join(context.extensionPath, "bg.jpg"), settings.get("opacity"))
      : "";
    if (!background.update(target, wanted)) return;
  } catch (error) {
    vscode.window.showErrorMessage(`Mimi background could not be updated: ${error.message}`);
    return;
  }
  // Reloading the window keeps the old stylesheet, so VS Code has to be restarted.
  const choice = await vscode.window.showInformationMessage(
    "Mimi background updated. Quit VS Code and open it again to see it.",
    "Quit VS Code"
  );
  if (choice) vscode.commands.executeCommand("workbench.action.quit");
}

async function setEnabled(context, value) {
  const settings = vscode.workspace.getConfiguration(SECTION);
  await settings.update("enabled", value, vscode.ConfigurationTarget.Global);
  await sync(context);
}

function activate(context) {
  context.subscriptions.push(
    vscode.commands.registerCommand("mimiHoodie.applyBackground", () => setEnabled(context, true)),
    vscode.commands.registerCommand("mimiHoodie.removeBackground", () => setEnabled(context, false)),
    vscode.workspace.onDidChangeConfiguration((event) => {
      if (event.affectsConfiguration(SECTION)) sync(context);
    })
  );
  sync(context);
}

module.exports = { activate };
