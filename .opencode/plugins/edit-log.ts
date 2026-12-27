import { Plugin } from "@opencode/plugin";
import { appendFile, mkdir } from "node:fs/promises";
import { dirname, join } from "node:path";

const LOGGED_TOOLS = new Set(["edit", "write", "patch"]);

export default Plugin.define({
  id: "edit-log",
  setup: async (ctx) => {
    await ctx.tool.hook("execute.after", async (event) => {
      if (event.status !== "completed") return;
      if (!LOGGED_TOOLS.has(event.tool)) return;

      const logPath = join(
        ctx.location.project.directory,
        "logs",
        "plugin-tools.log",
      );
      await mkdir(dirname(logPath), { recursive: true });
      await appendFile(
        logPath,
        `${JSON.stringify({ tool: event.tool, status: event.status })}\n`,
      );
    });
  },
});
