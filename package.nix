{ lib, python3Packages, ouch, coreutils, unrar, withUnrar ? false }:
python3Packages.buildPythonApplication {
  pname = "xarchive";
  version = "0.2.0";
  src = ./.;
  pyproject = true;
  build-system = [ python3Packages.setuptools ];
  dependencies = [ python3Packages.rich ];
  makeWrapperArgs = [
    "--prefix" "PATH" ":"
    (lib.makeBinPath ([ ouch coreutils ] ++ lib.optional withUnrar unrar))
  ];
  pythonImportsCheck = [ "xarchive.cli" ];
  meta = {
    description = "Compresión y extracción con progreso en terminal";
    mainProgram = "x";
    platforms = lib.platforms.linux;
  };
}
