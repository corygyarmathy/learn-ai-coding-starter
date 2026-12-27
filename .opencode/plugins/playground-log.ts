import { Plugin } from "@opencode/plugin";
import { appendFile, mkdir } from "node:fs/promises";
import { dirname, join } from "node:path";

export default Plugin.define({
  id: "playground-log",
  setup: async (ctx) => {
    await ctx.shell.hook("create.before", async (event) => {
      if (!event.command.includes("playground/server.py")) return;

      const logPath = join(
        ctx.location.project.directory,
        "logs",
        "plugin-playground.log",
      );
      await mkdir(dirname(logPath), { recursive: true });
      await appendFile(
        logPath,
        `playground shell request: ${event.command} (cwd: ${event.cwd})\n`,
      );
    });
  },
});
