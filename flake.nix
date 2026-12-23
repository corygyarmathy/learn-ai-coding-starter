{
  description = "boot.dev learn-ai-coding project";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs =
    {
      self,
      nixpkgs,
      flake-utils,
    }:
    flake-utils.lib.eachDefaultSystem (
      system:
      let
        pkgs = import nixpkgs { inherit system; };
      in
      {
        # `nix develop` - reproducible dev environment.
        devShells.default = pkgs.mkShell {
          packages = with pkgs; [
            # Go toolchain
            python313
            uv
            python3Packages.pytest
            ruff
            ty
            bun

            opencode

            # Database tools
            # goose
            # sqlc
            # postgresql_18

            # API tools
            # oapi-codegen
            # bruno-cli

            # TUI dev tools
            # asciinema
            # asciinema-agg # `agg`, renders a .cast to the README's demo gif
          ];

          shellHook = ''
            # export DATABASE_URL="postgres://typing:typing@localhost:5432/typing?sslmode=disable"
            # Dev-only placeholder; config.go's prod guard rejects it when APP_ENV=production.
            # export JWT_SECRET="dev-only-change-me"
            # export GOFLAGS="-mod=readonly"
            # The flake's go_1_26 is the only toolchain; fail loudly rather than
            # silently downloading one if go.mod ever outruns nixpkgs.
            # export GOTOOLCHAIN="local"
            # echo "typist dev shell"
            # echo "  go:        $(go version | cut -d' ' -f3)"
            # echo "  goose:     $(goose --version 2>&1 | head -1)"
            # echo "  sqlc:      $(sqlc version)"
            # echo ""
            # echo "Run 'make help' to list all make commands."
          '';
        };
      }
    );
}
