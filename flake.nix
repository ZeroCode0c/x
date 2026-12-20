{
  description = "x — compresión y extracción de archivos con dos argumentos";
  inputs.nixpkgs.url = "github:nixos/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" ];
      eachSystem = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in {
      packages = eachSystem (pkgs: rec {
        x = pkgs.callPackage ./package.nix { };
        default = x;
      });

      homeModules.default = import ./home.nix;

      checks = eachSystem (pkgs: {
        roundtrip = pkgs.runCommand "x-roundtrip" {
          nativeBuildInputs = [ pkgs.gnutar self.packages.${pkgs.stdenv.hostPlatform.system}.x ];
        } ''
          export XDG_CONFIG_HOME="$TMPDIR/config"
          bash ${./tests/roundtrip.sh}
          touch "$out"
        '';
      });
    };
}
