import { Plugin } from "@opencode/plugin";

export default Plugin.define({
  id: "run-slop",
  setup: async (ctx) => {
    await ctx.tool.transform((tools) => {
      tools.add({
        name: "run_slop",
        description: "Run a SlopLang file with Sloperator",
        input: {
          type: "object",
          properties: {
            path: {
              type: "string",
              description: "Path to the SlopLang (.slop) file to run",
            },
          },
          required: ["path"],
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async (input) => {
          const { path } = input as { path: string };

          try {
            const proc = Bun.spawn(
              ["uv", "run", "--no-active", "sloperator.py", path],
              {
                cwd: ctx.location.project.directory,
                stdout: "pipe",
                stderr: "pipe",
              },
            );

            const [stdout, stderr] = await Promise.all([
              new Response(proc.stdout).text(),
              new Response(proc.stderr).text(),
            ]);
            const exitCode = await proc.exited;

            return {
              content: JSON.stringify({ stdout, stderr, exitCode }),
            };
          } catch (error) {
            return {
              content: JSON.stringify({
                stdout: "",
                stderr: error instanceof Error ? error.message : String(error),
                exitCode: 1,
              }),
            };
          }
        },
      });
    });

    await ctx.tool.transform((tools) => {
      tools.update("run_slop", (tool) => {
        tool.description +=
          "\n\nUse this tool to run individual .slop examples when checking language behavior. Use the test suite for regression testing.";
      });
    });
  },
});
