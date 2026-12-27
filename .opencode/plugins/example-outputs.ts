import { Plugin } from "@opencode/plugin";
import { readdir } from "node:fs/promises";
import { join } from "node:path";

export default Plugin.define({
  id: "example-outputs",
  setup: async (ctx) => {
    await ctx.tool.transform((tools) => {
      tools.add({
        name: "example_outputs",
        description:
          "Run every examples/*.slop file and return each file's name, exit code, and first output line",
        input: {
          type: "object",
          properties: {},
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async () => {
          const examplesDir = join(ctx.location.project.directory, "examples");
          const files = (await readdir(examplesDir))
            .filter((file) => file.endsWith(".slop"))
            .sort();

          const examples = await Promise.all(
            files.map(async (name) => {
              try {
                const proc = Bun.spawn(
                  [
                    "uv",
                    "run",
                    "--no-active",
                    "sloperator.py",
                    join(examplesDir, name),
                  ],
                  {
                    cwd: ctx.location.project.directory,
                    stdout: "pipe",
                    stderr: "ignore",
                  },
                );

                const stdout = await new Response(proc.stdout).text();
                const exitCode = await proc.exited;

                return {
                  name,
                  exitCode,
                  firstLine: stdout.split(/\r?\n/, 1)[0] ?? "",
                };
              } catch (error) {
                return {
                  name,
                  exitCode: 1,
                  firstLine:
                    error instanceof Error ? error.message : String(error),
                };
              }
            }),
          );

          return {
            content: JSON.stringify({ examples }),
          };
        },
      });
    });
  },
});
