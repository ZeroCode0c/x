{ config, lib, pkgs, ... }:
let
  cfg = config.programs.x;
in {
  options.programs.x = {
    enable = lib.mkEnableOption "x, compresión y extracción de archivos";
    withUnrar = lib.mkEnableOption "extracción de RAR con unrar";
  };
  config = lib.mkIf cfg.enable {
    home.packages = [ (pkgs.callPackage ./package.nix { inherit (cfg) withUnrar; }) ];
  };
}
